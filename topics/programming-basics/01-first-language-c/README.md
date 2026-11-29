# 第一门语言 C 与环境 {#c-first-language-c}

> [编程入门](../) › 第一门语言 C 与环境

为什么选 C；安装 gcc / clang、编辑器；预处理→编译→汇编→链接；用 `-std=` 指定语言标准。

## 这一章能判断什么 {#_1}

读完应能说明为什么第一门语言选 C，能在终端里编译运行一个程序，并分清预处理、编译、汇编、链接各自的输入和输出。前置是 [零基础入门](../../getting-started/)；终端里切换目录、运行命令可以和 [Linux 与 Shell](../../cs-basics/03-linux-shell/) 一起学。[核心概念](../02-core-concepts/) 接着讲类型、控制流和函数。

## 适用条件 {#_2}

要看清 `gcc hello.c` 停在哪一步，用 `-E`、`-S`、`-c` 把预处理、编译和汇编分开。要让同一份源码按你指定的标准解释，显式写 `-std=`，并打开 `-Wall -Wextra`。当前 GCC 手册里 `-std=c23` 和已废弃的 `-std=c2x` 都表示 ISO C23，不写 `-std` 时默认是 `gnu23`。Clang 18 及以后可以用 `-std=c23`，Clang 9 及以后可以用 `-std=c2x`。

## 知识要点 {#_3}

### 为什么第一门语言选 C {#c}

- **离机器近**：C 的变量、数组、指针几乎直接对应内存和地址，学 C 的过程就是在验证 [计算机组成](../../cs-basics/01-computer-organization/) 和 [操作系统](../../cs-basics/02-operating-systems/) 里的概念。
- **小而稳定**：语言核心很小，关键字只有几十个；几十年来写法变化不大，教材和资料丰富。
- **基础设施的语言**：Linux 内核、Git、SQLite、Python 解释器（CPython）、很多数据库和嵌入式程序都用 C 写成。
- **为后续语言打底**：Java 的语法大量借鉴 C 系语言；理解了 C 的指针和手动内存管理，就能真正明白 Java 的引用和垃圾回收替你做了什么。
- **代价**：C 不检查数组越界，不自动回收内存，错误往往在运行时才暴露，甚至表现为「看起来正常」。所以本阶段会同时学习编译警告、AddressSanitizer 等工具（见 [工具、调试与测试](../04-tools-debugging/)）。

| 对比项 | C | Java | Python |
|--------|---|------|--------|
| 运行方式 | 编译成机器码直接运行 | 编译成字节码，由 JVM 运行 | 解释器运行 |
| 内存管理 | 手动 `malloc` / `free` | 垃圾回收 | 垃圾回收 |
| 类型 | 静态类型 | 静态类型 | 动态类型 |
| 越界访问 | 不检查，未定义行为 | 抛出异常 | 抛出异常 |

### C 的标准版本 {#c_1}

C 由 ISO 标准化，常说的版本有 C89 / C90、C99、C11、C17 和最新的 **C23**（GCC 手册里的名字是 `iso9899:2024`，2024 年出版的 2023 修订）。本路线统一用 C23。

当前 [GCC 手册：C Dialect Options](https://gcc.gnu.org/onlinedocs/gcc/C-Dialect-Options.html) 把 `-std=c23`、`-std=c2x` 和 `iso9899:2024` 都列为 ISO C23，并写明 `c2x` 这个名字已废弃。不写 `-std` 时，C 代码的默认是 GNU 方言的 ISO C23（`gnu23`）。这一页没有给出某个 GCC 版本号作为门槛，也没有给出 `__STDC_VERSION__` 的具体宏值，所以这里不写那些数字。

[Clang C 语言特性支持状态](https://clang.llvm.org/c_status.html) 写明：`-std=c23` 从 Clang 18 起可用，`-std=c2x` 从 Clang 9 起可用。

为了让同一份源码按你指定的标准解释，总是显式写出 `-std=`。编译器若不认识这个选项，先看它的 `--version` 和自己的手册，不要猜一个版本门槛。

### 安装编译器与编辑器 {#_4}

| 系统 | 安装方式 | 验证 |
|------|----------|------|
| Linux（Debian / Ubuntu） | `sudo apt install build-essential` | `gcc --version` |
| macOS | `xcode-select --install` 安装命令行工具 | `clang --version` |
| Windows | 推荐先安装 WSL，再在其中按 Linux 方式安装 | `gcc --version` |

- 编译器若不认识 `-std=c23`，先看 `--version` 和该版本自己的手册，不要猜一个临时选项名。
- macOS 上输入 `gcc` 实际调用的是苹果的 Clang，`gcc --version` 的输出里能看到这一点。
- 编辑器推荐 [VS Code](https://code.visualstudio.com/docs/languages/cpp) 加微软的 C/C++ 扩展；也可以用 Vim、CLion 等。编辑器只是写代码的地方，编译和运行仍建议在终端中完成，弄清每一步在做什么。

### 第一个程序 {#_5}

```c
#include <stdio.h>

int main(void) {
    printf("Hello, C!\n");
    return 0;
}
```

同一点的 Java 对照：

```java
class HelloC {
    public static void main(String[] args) {
        System.out.println("Hello, C!");
    }
}
```


- `#include <stdio.h>`：引入标准输入输出库的声明，`printf` 就声明在里面。
- `int main(void)`：程序入口，`void` 表示不接收参数；返回值 `0` 表示运行成功，会成为进程的退出码。
- `\n` 是换行符；语句以分号结尾；花括号包围函数体。

保存为 `hello.c`，在同一目录的终端里执行：

```bash
gcc -std=c23 -Wall -Wextra hello.c -o hello   # 旧版编译器把 c23 换成 c2x
./hello
echo $?                                        # 查看退出码，应为 0
```

`-o hello` 指定输出文件名；不写时默认生成 `a.out`。

### 从源代码到可执行文件 {#_6}

```mermaid
flowchart LR
  A[hello.c] -- 预处理 --> B[hello.i]
  B -- 编译 --> C[hello.s]
  C -- 汇编 --> D[hello.o]
  D -- 链接 --> E[hello]
```

| 阶段 | 命令 | 做了什么 |
|------|------|----------|
| 预处理 | `gcc -E hello.c -o hello.i` | 展开 `#include` 和宏、删除注释；`hello.i` 有几百行，因为 `stdio.h` 的内容被整个贴了进来 |
| 编译 | `gcc -S hello.i -o hello.s` | 把 C 翻译成汇编代码 |
| 汇编 | `gcc -c hello.s -o hello.o` | 把汇编翻译成机器码，得到目标文件，但 `printf` 的地址还空着 |
| 链接 | `gcc hello.o -o hello` | 把目标文件和 C 标准库组合起来，填上 `printf` 等函数的地址 |

平时一条 `gcc hello.c -o hello` 会自动完成全部四步。分步执行一遍很有价值：以后看到「`undefined reference to` 某函数」就知道是**链接**阶段找不到定义，而「`expected ';'`」是**编译**阶段的语法错误。打开 `hello.s` 还可能发现编译器把 `printf` 换成了更简单的 `puts`，这是允许的优化。

### 编译选项与读懂报错 {#_7}

建议从第一天起就用这组选项，把警告当作错误对待：

```bash
gcc -std=c23 -Wall -Wextra -pedantic -g hello.c -o hello
```

- `-Wall -Wextra`：开启常用和额外的警告，很多 bug 在编译时就能被指出。
- `-pedantic`：对不符合所选标准的写法给出警告。
- `-g`：加入调试信息，供 gdb 使用。
- 想强制自己清零警告，可以再加 `-Werror`，把警告视为错误。

下面这段是漏写分号、又有未使用变量时常见的编译器提示：

```c
#include <stdio.h>

int main(void) {
    int unused = 42
    printf("Hello\n");
    return 0;
}
```

```text
hello.c: In function ‘main’:
hello.c:5:5: error: expected ‘,’ or ‘;’ before ‘printf’
    5 |     printf("Hello\n");
      |     ^~~~~~
hello.c:4:9: warning: unused variable ‘unused’ [-Wunused-variable]
    4 |     int unused = 42
      |         ^~~~~~
```

读报错的方法：`hello.c:5:5` 是「文件:行:列」；`error` 必须修复，`warning` 也应修复；**先看第一条**，后面的错误常常是第一条引起的连锁反应；缺分号这类错误往往报在**下一行**，因为编译器读到 `printf` 才发现上一句没结束。同样的代码交给 Clang，会直接指向第 4 行末尾并提示 `expected ';' at end of declaration`，不同编译器的措辞不同，但定位思路一样。看不懂的英文报错可以参考 [技术英语](../../getting-started/05-tech-english/) 中的拆解方法。

## 常见误区 {#_8}

- **「能编译通过就是对的」**：C 中大量错误（越界、未初始化、内存泄漏）编译器不报错，要靠警告、测试和 AddressSanitizer 一起把关。
- **忽略警告**：警告往往就是 bug 的提示，养成零警告的习惯。
- **把 `void main()` 当标准写法**：标准规定的入口是 `int main(void)` 或 `int main(int argc, char *argv[])`。
- **照抄古老教程**：K&R 第 2 版讲的是 C89，一些写法（如 `gets`，已在 C11 中被删除）已经不安全或不再存在；查资料时注意标准版本。
- **只用 IDE 的运行按钮**：不知道背后执行了什么命令，环境一出问题就无从下手。

## 实践任务 {#_9}

1. 安装编译器，记录 `gcc --version`（或 `clang --version`）的输出，确定你应该用 `-std=c23` 还是 `-std=c2x`。
2. 编写并运行 Hello World，把 `return 0;` 改成 `return 3;`，用 `echo $?` 观察退出码变化。
3. 用 `-E`、`-S`、`-c` 分步编译 `hello.c`，用 `wc -l` 查看 `hello.i` 有多少行，打开 `hello.s` 找到字符串 `"Hello, C!"`。
4. 写一个程序输出 `__STDC_VERSION__` 的值，分别用 `-std=c17` 和 `-std=c23`（或 `c2x`）编译，比较结果。
5. 故意制造 3 种错误：缺分号、拼错 `printf`、删掉 `#include <stdio.h>`，记录每种错误的报错信息并分别解释。

## 资料索引 {#_10}

- [CS50x Week 1: C](https://cs50.harvard.edu/x/weeks/1/) — 哈佛 CS50 用 C 讲编程入门的第一周，含视频、讲义和自动评测的习题（英文）
- [GCC 手册：Overall Options](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — `-E`、`-S`、`-c`、`-o` 等控制编译阶段的选项（英文）
- [GCC 手册：C Dialect Options](https://gcc.gnu.org/onlinedocs/gcc/C-Dialect-Options.html) — `-std=` 可选的全部 C 标准及默认值（英文）
- [Clang C 语言特性支持状态](https://clang.llvm.org/c_status.html) — Clang 各版本对 C23 等标准特性的支持表（英文）
- [Modern C](https://gustedt.gitlabpages.inria.fr/modern-c/) — 法国 INRIA 研究员 Jens Gustedt 著，面向现代 C 标准的教材，作者提供免费电子版（英文）
- [Beej's Guide to C Programming](https://beej.us/guide/bgc/) — 轻松易读的免费 C 教程，适合配合本阶段通读（英文）

## 检查 {#_11}

先独立作答，再展开参考答案核对。

1. 【单选】`gcc -c main.c` 的产物是：
    - A. 预处理后的 `main.i`
    - B. 汇编代码 `main.s`
    - C. 目标文件 `main.o`
    - D. 可执行文件 `a.out`
2. 【简答】`hello.c:12:3: error: ...` 中的 `12` 和 `3` 分别表示什么？为什么建议先处理第一条报错？

<details markdown><summary>参考答案</summary>

1. C — `-c` 完成预处理、编译、汇编，停在链接之前。
2. 12 是行号，3 是列号。后面的报错常由第一条错误连锁引起，修好第一条后很多后续报错会自动消失。

</details>

---

[返回 编程入门](../) · [下一节：核心概念](../02-core-concepts/) →

