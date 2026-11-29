# 工具、调试与测试 {#tools-debugging}

> [编程入门](../) › 工具、调试与测试

编译警告、gdb、Valgrind / AddressSanitizer、make 与 Makefile、assert 测试。

## 这一章能判断什么 {#_1}

读完应能用警告、Sanitizer、gdb 和 make 把内存错误拦在交付之前。前置是 [内存与数据](../03-memory-and-data/)：会用指针、`malloc` / `free`，写过多文件程序。[问题求解](../05-problem-solving/) 和 [C 小项目](../06-small-projects/) 都会用到这些工具。

## 适用条件 {#_2}

发布构建定义 `NDEBUG` 时，`assert` 整行会被拿掉，所以不要把 `fclose` 这种有副作用的调用写在 `assert` 里。Makefile 的配方行必须以 Tab 开头，空格会报 `missing separator`。调试时用 `-O0 -g`，不要用 `-O2` 单步。

## 知识要点 {#_3}

### 调试工作流 {#_4}

```mermaid
flowchart LR
  A[写代码] --> B[零警告编译]
  B --> C[ASan 运行测试]
  C -- 报错 --> D[gdb 定位]
  D --> A
  C -- 通过 --> E[提交 Git]
```

遇到 bug 时先**稳定复现**，再**缩小范围**（删减输入、注释代码、二分定位），最后**验证修复**并补一个能抓住它的测试。

### 编译警告 {#_5}

推荐的日常编译选项：

```bash
gcc -std=c23 -Wall -Wextra -pedantic -g -O0 main.c -o main
```

| 警告 | 通常意味着 |
|------|------------|
| `unused variable` | 变量定义了没用，可能写错了变量名 |
| `format '%d' expects argument of type 'int'` | `printf` 格式符和参数类型不匹配 |
| `suggest parentheses around assignment used as truth value` | 在 `if` 里把 `==` 写成了 `=` |
| `comparison of integer expressions of different signedness` | 有符号和无符号比较，结果可能出乎意料 |
| `control reaches end of non-void function` | 有返回值的函数存在没有 `return` 的路径 |
| `function returns address of local variable` | 返回了栈上局部变量的地址 |

想更严格还可以加 `-Wconversion`（隐式转换丢失精度）、`-Wshadow`（变量遮蔽）。GCC 的 `-fanalyzer` 能做静态分析，发现部分内存泄漏和空指针解引用。

### AddressSanitizer 与 UndefinedBehaviorSanitizer {#addresssanitizer-undefinedbehaviorsanitizer}

Sanitizer 是编译器在程序中插入检查代码的工具，GCC 和 Clang 都支持，只需加编译选项，程序运行时一旦出错就打印报告并停止。[AddressSanitizer 文档](https://clang.llvm.org/docs/AddressSanitizer.html) 写明，典型减速大约是 2 倍。它要重新编译才能插入检查。

| 工具 | 选项 | 能发现 |
|------|------|--------|
| AddressSanitizer（ASan） | `-fsanitize=address` | 堆 / 栈 / 全局数组越界、use-after-free、重复释放、内存泄漏（在 Linux 上由内置的 LeakSanitizer 报告） |
| UndefinedBehaviorSanitizer（UBSan） | `-fsanitize=undefined` | 有符号整数溢出、除以零、非法移位、空指针解引用等未定义行为 |

下面的程序有一个差一错误，它能正常编译，不加检查时运行也可能「看起来没问题」：

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int *a = malloc(5 * sizeof *a);
    if (a == nullptr) {
        return EXIT_FAILURE;
    }
    for (int i = 0; i <= 5; i++) {   // 差一错误：i == 5 时越界
        a[i] = i;
    }
    printf("%d\n", a[0]);
    free(a);
    return 0;
}
```

```bash
gcc -std=c23 -Wall -Wextra -g -fsanitize=address,undefined bug.c -o bug
./bug
```

下面这段 ASan 报告省略了地址细节，用来对照读法。这次没有重新编译：

```text
==253737==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x503000000054 ...
WRITE of size 4 at 0x503000000054 thread T0
    #0 0x560d59e232c0 in main /tmp/pb4/bug.c:10
...
0x503000000054 is located 0 bytes after 20-byte region [0x503000000040,0x503000000054)
allocated by thread T0 here:
    #0 0x7fbcedcf4c57 in malloc ../../../../src/libsanitizer/asan/asan_malloc_linux.cpp:69
    #1 0x560d59e231fb in main /tmp/pb4/bug.c:5
```

同一点的 Java 对照：

```java
class BoundsCheck {
    public static void main(String[] args) {
        int[] a = new int[5];
        boolean rejected = false;
        try {
            for (int i = 0; i <= 5; i++) {
                a[i] = i;
            }
        } catch (ArrayIndexOutOfBoundsException ex) {
            rejected = true;
        }
        if (!rejected) {
            throw new AssertionError("下标 5 应被拒绝");
        }
        System.out.println("下标 5 被拒绝：ArrayIndexOutOfBoundsException");
    }
}
```


读法：错误类型是 `heap-buffer-overflow`（堆越界）；`WRITE of size 4` 表示写入了 4 字节（一个 `int`）；出错位置在 `bug.c` 第 10 行；越界地址紧挨在第 5 行 `malloc` 的 20 字节区域之后，也就是 `a[5]`。加 `-g` 才能看到文件名和行号。

忘记 `free` 时，程序结束会得到 LeakSanitizer 报告，例如 `Direct leak of 100 byte(s) in 1 object(s) allocated from: ... in main leak.c:5`；有符号溢出则由 UBSan 报告 `runtime error: signed integer overflow: 2147483647 + 1 cannot be represented in type 'int'`。

### Valgrind {#valgrind}

Valgrind 不需要重新编译，直接运行已有的程序（建议带 `-g` 编译以显示行号）：

```bash
valgrind --leak-check=full ./app
```

- 它在模拟的 CPU 上运行程序，能发现非法读写、使用未初始化的值、内存泄漏。[Valgrind Quick Start](https://valgrind.org/docs/manual/quick-start.html) 举例说，程序会比平常慢很多（例如 20 到 30 倍）。
- 主要支持 Linux；在较新的 macOS（尤其是 Apple 芯片）上基本无法使用，这时用 ASan。
- 不要同时使用 ASan 和 Valgrind：用 ASan 编译的程序不能再放到 Valgrind 下运行。

### gdb {#gdb}

gdb 让程序在指定位置暂停，查看变量、单步执行。编译时加 `-g -O0`，然后 `gdb ./app` 启动：

| 命令 | 作用 |
|------|------|
| `break main` / `break stats.c:20` | 在函数或某行设置断点 |
| `run` | 运行程序（可带参数：`run input.txt`） |
| `next` / `step` | 执行下一行；`step` 会进入函数内部 |
| `print x` / `print *p` / `print a[2]` | 查看变量和表达式的值 |
| `backtrace` | 查看调用栈：当前在哪个函数、是谁调用的 |
| `frame 1` | 切换到调用栈的第 1 层，查看那里的局部变量 |
| `watch total` | 变量值被修改时自动暂停 |
| `continue` / `quit` | 继续运行 / 退出 |

定位段错误的最快方法：在 gdb 中 `run`，程序崩溃后输入 `backtrace`，就能看到崩溃发生在哪个文件的哪一行，以及调用链。macOS 上通常用功能类似的 LLDB，命令略有不同（如 `breakpoint set`，常用缩写 `b`、`n`、`s`、`p`、`bt` 两者通用）。

### make 与 Makefile {#make-makefile}

make 根据文件的修改时间，只重新编译改动过的部分。下面是一个小项目的结构和 Makefile：

```text
stats/
├── Makefile
├── stats.h        # 函数声明
├── stats.c        # 函数实现
├── main.c         # 主程序
└── test_stats.c   # 测试
```

```makefile
CC      = gcc
CFLAGS  = -std=c23 -Wall -Wextra -pedantic -g -fsanitize=address,undefined

OBJS    = stats.o

.PHONY: all test clean

all: app

app: main.o $(OBJS)
	$(CC) $(CFLAGS) $^ -o $@

test_stats: test_stats.o $(OBJS)
	$(CC) $(CFLAGS) $^ -o $@

%.o: %.c stats.h
	$(CC) $(CFLAGS) -c $< -o $@

test: test_stats
	./test_stats

clean:
	rm -f *.o app test_stats
```

- 规则格式是「目标: 依赖」，下一行用 **Tab**（不能是空格）开头写命令。
- 自动变量：`$@` 是目标，`$<` 是第一个依赖，`$^` 是全部依赖。
- `%.o: %.c stats.h` 是模式规则：任何 `.o` 由同名 `.c` 生成，头文件改了也会重新编译。
- `.PHONY` 声明 `all`、`test`、`clean` 不是真实文件。
- 开发阶段让所有目标都带上 Sanitizer 和 `-g`，每次运行都顺便做内存检查；发布或测性能时再去掉 `-fsanitize=…` 并改用 `-O2`。修改 `CFLAGS` 后要先 `make clean`，否则旧的目标文件不会重新编译。

在项目目录中运行 `make` 构建程序，`make test` 运行测试，`make clean` 删除产物。

### 用 assert 写测试 {#assert}

`<assert.h>` 的 `assert(条件)` 在条件为假时打印文件名、行号和表达式，然后终止程序。用它可以写出最简单的单元测试：

```c
// 文件：stats.h
#ifndef STATS_H
#define STATS_H

#include <stddef.h>

// 返回 a[0..n-1] 的平均值；n 为 0 时返回 0.0
double stats_mean(const int a[], size_t n);

// 返回最大值；要求 n > 0
int stats_max(const int a[], size_t n);

#endif
```

```c
// 文件：stats.c
#include "stats.h"

#include <assert.h>

double stats_mean(const int a[], size_t n) {
    if (n == 0) {
        return 0.0;
    }
    long long sum = 0;
    for (size_t i = 0; i < n; i++) {
        sum += a[i];
    }
    return (double)sum / (double)n;
}

int stats_max(const int a[], size_t n) {
    assert(n > 0 && "stats_max 需要非空数组");
    int m = a[0];
    for (size_t i = 1; i < n; i++) {
        if (a[i] > m) {
            m = a[i];
        }
    }
    return m;
}
```

```c
// 文件：test_stats.c
#include <assert.h>
#include <math.h>
#include <stdio.h>

#include "stats.h"

static bool nearly_equal(double x, double y) {
    return fabs(x - y) < 1e-9;
}

static void test_mean(void) {
    const int a[] = {1, 2, 3, 4};
    assert(nearly_equal(stats_mean(a, 4), 2.5));
    assert(nearly_equal(stats_mean(a, 0), 0.0));      // 边界：空数组
}

static void test_max(void) {
    const int a[] = {-5, -2, -9};
    assert(stats_max(a, 3) == -2);                     // 全是负数
    const int one[] = {7};
    assert(stats_max(one, 1) == 7);                    // 只有一个元素
}

int main(void) {
    test_mean();
    test_max();
    puts("全部测试通过");
    return 0;
}
```

同一点的 Java 对照：

```java
class StatsMean {
    static double statsMean(int[] a, int n) {
        if (n == 0) {
            return 0.0;
        }
        long sum = 0;
        for (int i = 0; i < n; i++) {
            sum += a[i];
        }
        return (double) sum / (double) n;
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 3, 4};
        if (Math.abs(statsMean(a, 4) - 2.5) >= 1e-9) throw new AssertionError();
        if (Math.abs(statsMean(a, 0) - 0.0) >= 1e-9) throw new AssertionError();
        System.out.println("mean 2.5 / empty 0.0");
    }
}
```

同一点的 Java 对照：

```java
class StatsMax {
    static int statsMax(int[] a, int n) {
        if (n <= 0) {
            throw new AssertionError("stats_max 需要非空数组");
        }
        int m = a[0];
        for (int i = 1; i < n; i++) {
            if (a[i] > m) {
                m = a[i];
            }
        }
        return m;
    }

    public static void main(String[] args) {
        if (statsMax(new int[] {-5, -2, -9}, 3) != -2) throw new AssertionError();
        if (statsMax(new int[] {7}, 1) != 7) throw new AssertionError();
        System.out.println("max -2 / 7");
    }
}
```

同一点的 Java 对照：

```java
class StatsChecks {
    static double statsMean(int[] a, int n) {
        if (n == 0) return 0.0;
        long sum = 0;
        for (int i = 0; i < n; i++) sum += a[i];
        return (double) sum / (double) n;
    }

    static int statsMax(int[] a, int n) {
        if (n <= 0) throw new AssertionError("stats_max 需要非空数组");
        int m = a[0];
        for (int i = 1; i < n; i++) if (a[i] > m) m = a[i];
        return m;
    }

    public static void main(String[] args) {
        // NDEBUG 关掉的是 C 的 assert。这里的检查始终执行，避免断言里藏副作用。
        int[] a = {1, 2, 3, 4};
        if (Math.abs(statsMean(a, 4) - 2.5) >= 1e-9) throw new AssertionError();
        if (Math.abs(statsMean(a, 0) - 0.0) >= 1e-9) throw new AssertionError();
        if (statsMax(new int[] {-5, -2, -9}, 3) != -2) throw new AssertionError();
        if (statsMax(new int[] {7}, 1) != 7) throw new AssertionError();
        System.out.println("全部测试通过");
    }
}
```


- 每个函数至少测试：正常情况、边界情况（空、一个元素、全部相同、负数、最大值）、错误输入。
- `assert` 在定义了 `NDEBUG` 宏时（例如 `-DNDEBUG`）会被全部移除，所以**不要把有副作用的代码写在 `assert` 里**，也不要用它处理用户输入错误；它用来检查「按程序逻辑不可能发生」的情况。
- 修复一个 bug 后，先写一个能复现它的测试，再修改代码，以后就不会再犯同样的错误。

> [!TIP]
> 把 `make test` 当作提交前的固定步骤：零警告、测试全过、Sanitizer 无报告，再 `git commit`。

## 常见误区 {#_6}

- **「程序没崩溃就没有内存错误」**：越界写入可能悄悄改坏别的数据，过很久才在别处出问题，要用 Sanitizer 主动检查。
- **满屏 `printf` 调试**：简单场景可以，但 gdb 的断点和 `backtrace` 通常更快，也不用改代码。
- **Makefile 里用空格缩进**：会报 `missing separator`，命令行必须以 Tab 开头。
- **在 `assert` 里调用有副作用的函数**：发布版本定义 `NDEBUG` 后整行消失，程序行为随之改变。
- **用 `-O2` 调试**：优化后变量可能被合并或消除，单步执行时跳来跳去，调试时用 `-O0 -g`。

## 实践任务 {#_7}

1. 把之前写过的所有练习用 `-Wall -Wextra -pedantic` 重新编译，清零全部警告并记录每类警告的原因。
2. 编译运行上面的 `bug.c`，读懂 ASan 报告后修复；再分别写出 use-after-free 和重复释放的例子，观察 ASan 报告的错误类型。
3. 用 gdb 调试一个会段错误的程序（例如解引用空指针）：`run` 后用 `backtrace` 找到出错行，用 `print` 查看相关变量。
4. 按上面的结构建立 `stats/` 项目，补充 `stats_min` 和 `stats_median` 函数及其测试，`make test` 全部通过。
5. 故意把 Makefile 中的一个 Tab 换成空格，观察报错；修改 `stats.h` 后运行 `make`，观察哪些文件被重新编译。

## 资料索引 {#_8}

- [GCC 手册：Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) — 所有警告选项的官方说明（英文）
- [AddressSanitizer 文档](https://clang.llvm.org/docs/AddressSanitizer.html) — Clang 官方文档，说明 ASan 能发现的错误类型和用法，GCC 用法相同（英文）
- [UndefinedBehaviorSanitizer 文档](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html) — UBSan 的各项检查与选项（英文）
- [GDB 官方文档](https://sourceware.org/gdb/documentation/) — GDB 用户手册，入门先读「A Sample GDB Session」一章（英文）
- [Valgrind Quick Start Guide](https://valgrind.org/docs/manual/quick-start.html) — 几分钟上手 Valgrind 内存检查（英文）
- [GNU make 手册](https://www.gnu.org/software/make/manual/make.html) — make 的官方手册，规则、变量、模式规则都有详细说明（英文；中文入门可读阮一峰的 [Make 命令教程](https://www.ruanyifeng.com/blog/2015/02/make.html)）

## 检查 {#_9}

先独立作答，再展开参考答案核对。

1. 【单选】Makefile 中命令行报 `missing separator`，最可能的原因是：
    - A. 没有写 `.PHONY`
    - B. 命令行用空格而不是 Tab 缩进
    - C. 变量名太长
    - D. 没有 `clean` 目标
2. 【简答】下面的写法有什么隐患？`assert(fclose(fp) == 0);`

<details markdown><summary>参考答案</summary>

1. B — make 要求命令行以 Tab 开头。
2. `fclose` 有副作用（关闭文件）。定义 `NDEBUG` 后整个 `assert` 被移除，文件不会被关闭。应先调用 `int rc = fclose(fp);`，再检查 `rc`。

</details>

---

← [上一节：内存与数据](../03-memory-and-data/) · [返回 编程入门](../) · [下一节：问题求解](../05-problem-solving/) →

