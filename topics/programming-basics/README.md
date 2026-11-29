# 编程入门 {#programming-basics}

以 **C** 为第一门语言建立编程思维，看清程序和内存打交道的方式，能独立写出、调试小程序。阶段 3 再学 Java；进入 AI 前用 [Python 速成](../ai/00-python-bridge/) 补齐 Python。与深入专题 [编程](../programming/) 分工。语言定义规定了什么，写在 [编程](../programming/)。

> 相关主题：[计算机基础](../cs-basics/) · [Java 技术栈](../java/) · [编程](../programming/) · [学习路线](../roadmap/)

## 学习路径 {#_1}

```mermaid
flowchart LR
  A[第一门语言 C] --> B[核心概念] --> C[内存与数据]
  C --> D[工具调试测试] --> E[问题求解] --> F[C 小项目]
```


顺序是第一门语言与编译环境、核心概念、内存与数据、工具调试测试、问题求解、C 小项目。先能编译并读懂报错，再写类型、指针和动态内存，然后用警告和 Sanitizer 把错误拦下来，最后把一个小问题做成命令行程序。语言标准的逐条定义放在编程专题，不在本页展开。

## 子目录 {#_2}

| # | 子目录 | 内容 | 状态 |
|---|--------|------|------|
| 01 | [第一门语言 C 与环境](01-first-language-c/) | 为何选 C；gcc / clang；编译流程；C23 | 🟡 |
| 02 | [核心概念](02-core-concepts/) | 类型、控制流、函数、指针入门、多文件 | 🟡 |
| 03 | [内存与数据](03-memory-and-data/) | 数组、字符串、struct、malloc / free | 🟡 |
| 04 | [工具、调试与测试](04-tools-debugging/) | 警告、gdb、Valgrind、ASan、make | 🟡 |
| 05 | [问题求解](05-problem-solving/) | 伪代码；用 C 实现基础结构与算法 | 🟡 |
| 06 | [C 小项目](06-small-projects/) | 命令行工具、文件 IO、Makefile | 🟡 |
🟢 已完成 · 🟡 搭建中 · ⚪ 待开始

> [!TIP]
> 只想尽快做 Java 后端的，至少学完 02 核心概念和 03 内存与数据再进入 [Java 技术栈](../java/)；也可以用 MOOC.fi 或 dev.java 直接起步，但会错过 C 带来的内存直觉。

## 资料索引 {#_3}

下面按章汇总各章资料索引里已经列出的链接。

**第一门语言 C 与环境**

- [CS50x Week 1: C](https://cs50.harvard.edu/x/weeks/1/) — 哈佛 CS50 用 C 讲编程入门的第一周，含视频、讲义和自动评测的习题（英文）
- [GCC 手册：Overall Options](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) — `-E`、`-S`、`-c`、`-o` 等控制编译阶段的选项（英文）
- [GCC 手册：C Dialect Options](https://gcc.gnu.org/onlinedocs/gcc/C-Dialect-Options.html) — `-std=` 可选的全部 C 标准及默认值（英文）
- [Clang C 语言特性支持状态](https://clang.llvm.org/c_status.html) — Clang 各版本对 C23 等标准特性的支持表（英文）
- [Modern C](https://gustedt.gitlabpages.inria.fr/modern-c/) — 法国 INRIA 研究员 Jens Gustedt 著，面向现代 C 标准的教材，作者提供免费电子版（英文）
- [Beej's Guide to C Programming](https://beej.us/guide/bgc/) — 轻松易读的免费 C 教程，适合配合本阶段通读（英文）

**核心概念**

- [cppreference：C 语言参考](https://en.cppreference.com/w/c) — 最常用的 C 标准语言和库参考，标注了各特性出现在哪个标准版本（英文；网站会拦截部分自动化访问，浏览器访问正常）
- [CS50x Week 1: C](https://cs50.harvard.edu/x/weeks/1/) — 变量、条件、循环、函数；Week 2 讲数组和命令行参数（英文）
- [Beej's Guide to C Programming](https://beej.us/guide/bgc/) — 变量、运算符、函数、指针、多文件项目各有专章（英文，免费）
- [Modern C](https://gustedt.gitlabpages.inria.fr/modern-c/) — 按照现代 C 标准讲解类型、表达式和函数，对未定义行为讲得很细（英文，免费电子版）
- [GCC 手册：Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) — 每个警告选项检查什么，看不懂某条警告时查阅（英文）

**内存与数据**

- [CS50x Week 4: Memory](https://cs50.harvard.edu/x/weeks/4/) — 指针、`malloc`、`free`、内存布局，配有经典的「Pointer Fun with Binky」演示；Week 5 讲链表与哈希表（英文）
- [cppreference：字符串处理](https://en.cppreference.com/w/c/string/byte) — `string.h` 各函数的定义、返回值和注意事项（英文）
- [cppreference：动态内存管理](https://en.cppreference.com/w/c/memory) — `malloc`、`calloc`、`realloc`、`free` 的精确语义（英文）
- [SEI CERT C Coding Standard](https://wiki.sei.cmu.edu/confluence/display/c/SEI+CERT+C+Coding+Standard) — 卡内基梅隆大学的 C 安全编码规范，「Memory Management」「Strings」两部分对应本关（英文）
- [Beej's Guide to C Programming](https://beej.us/guide/bgc/) — 指针、数组、字符串、结构体、动态内存各有专章（英文，免费）

**工具、调试与测试**

- [GCC 手册：Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) — 所有警告选项的官方说明（英文）
- [AddressSanitizer 文档](https://clang.llvm.org/docs/AddressSanitizer.html) — Clang 官方文档，说明 ASan 能发现的错误类型和用法，GCC 用法相同（英文）
- [UndefinedBehaviorSanitizer 文档](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html) — UBSan 的各项检查与选项（英文）
- [GDB 官方文档](https://sourceware.org/gdb/documentation/) — GDB 用户手册，入门先读「A Sample GDB Session」一章（英文）
- [Valgrind Quick Start Guide](https://valgrind.org/docs/manual/quick-start.html) — 几分钟上手 Valgrind 内存检查（英文）
- [GNU make 手册](https://www.gnu.org/software/make/manual/make.html) — make 的官方手册，规则、变量、模式规则都有详细说明（英文；中文入门可读阮一峰的 [Make 命令教程](https://www.ruanyifeng.com/blog/2015/02/make.html)）

**问题求解**

- [Exercism C Track](https://exercism.org/tracks/c) — 免费的 C 语言练习题库，自带测试，可以申请导师代码审查（英文）
- [CS50x Week 5: Data Structures](https://cs50.harvard.edu/x/weeks/5/) — 用 C 讲链表、树、哈希表和字典树；Week 3 讲排序与递归（英文）
- [Hello 算法](https://github.com/krahets/hello-algo) — 中文图解数据结构与算法，每种结构都有 C 语言实现可以对照
- [VisuAlgo](https://visualgo.net/zh) — 排序、哈希表、链表等的动画演示，适合手动推演时对照
- [Project Euler](https://projecteuler.net/) — 数学与编程结合的经典题库，适合练习拆解问题和优化算法（英文）

**C 小项目**

- [getopt(3) — Linux manual page](https://man7.org/linux/man-pages/man3/getopt.3.html) — `getopt` 的权威说明，含完整示例；同站可查 `fopen`、`fmemopen` 等（英文）
- [CS50x Problem Set 5: Speller](https://cs50.harvard.edu/x/psets/5/speller/) — 用 C 和哈希表实现拼写检查器，与词频统计项目思路相通（英文）
- [Build Your Own Text Editor（kilo）](https://viewsourcecode.org/snaptoken/kilo/) — 一步步用 C 写出终端文本编辑器，适合作为下一个项目（英文）
- [GNU Coreutils Manual](https://www.gnu.org/software/coreutils/manual/coreutils.html) — `wc`、`grep` 之外的经典工具的选项和行为说明，可作为你的工具的「需求文档」（英文）
- [GNU Make Manual](https://www.gnu.org/software/make/manual/make.html) — Makefile 的官方手册（英文）
- [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) — 收集了「从零实现 Git、数据库、Shell 等」的教程，很多有 C 版本（英文）

