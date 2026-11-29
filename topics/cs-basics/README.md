# 计算机基础 {#cs-basics}

理解计算机、操作系统、网络和数据库怎么工作，掌握 Linux 命令行和 Git。与深入专题 [系统](../systems/) 分工：这里是入门顺序。

> 相关主题：[零基础入门](../getting-started/) · [编程入门](../programming-basics/) · [计算机理论](../cs-theory/) · [系统](../systems/) · [学习路线](../roadmap/)

## 学习路径 {#_1}

```mermaid
flowchart LR
  A[计算机组成] --> B[操作系统] --> C[Linux 与 Shell] --> D[Git]
  D --> E[计算机网络] --> F[数据结构与算法] --> G[数据库基础]
```


顺序是计算机组成、操作系统、Linux 与 Shell、Git、计算机网络、数据结构与算法、数据库基础。先看数和指令怎样在机器上跑，再看进程、终端和版本记录，然后是网络、数据结构和把数据存下来。

## 子目录 {#_2}

| # | 子目录 | 内容 | 状态 |
|---|--------|------|------|
| 01 | [计算机组成](01-computer-organization/) | 数的表示、CPU、存储层次 | 🟢 |
| 02 | [操作系统](02-operating-systems/) | 进程、线程、虚拟内存、文件系统 | 🟢 |
| 03 | [Linux 与 Shell](03-linux-shell/) | 终端、管道、权限、脚本 | 🟢 |
| 04 | [Git 版本控制](04-git/) | 提交、分支、合并、远程与 PR | 🟢 |
| 05 | [计算机网络](05-networking/) | TCP/IP、DNS、HTTP / HTTPS | 🟢 |
| 06 | [数据结构与算法](06-data-structures-algorithms/) | 复杂度、线性结构、树、图；用 C 练习 | 🟢 |
| 07 | [数据库基础](07-databases/) | SQL、索引、事务 | 🟢 |
🟢 已完成 · 🟡 搭建中 · ⚪ 待开始

## 理论基础 {#_3}

[理论基础](../cs-theory/) 是独立主题，不是本目录下面的选修小节。上表的 01–07 仍然是实践顺序，顺序不变。下面只是对照：实践里遇到「为什么成立」时，可以到网站上的对应章。这 14 章不在小程序打包的 35 篇里，小程序里的链接打不开这些章节。它们也不是写出第一个 C 程序的前置。

| 实践关 | 可选理论 | 它补充什么 |
|--------|----------|------------|
| 01 组成 | [命题与谓词](../cs-theory/01-logic/) · [可计算性](../cs-theory/13-computability/) | 条件的真假；无界模型与有限机器的差别 |
| 02 操作系统 | [证明与归纳](../cs-theory/03-proofs-induction/) · [有向图](../cs-theory/10-digraphs-dag/) | 不变式与终止；依赖成圈时为什么排不出顺序 |
| 04 Git | [关系](../cs-theory/02-sets-relations-functions/) · [有向图](../cs-theory/10-digraphs-dag/) | 偏序和 DAG 只作背景，命令仍以 Git 章为准 |
| 05 网络 | [图与度数](../cs-theory/05-graphs-degrees/) · [最短路](../cs-theory/11-shortest-path-proofs/) | 静态图上的连通和最短路，不代替协议 |
| 06 DSA | [图论入口](../cs-theory/05-graphs-degrees/) · [复杂度](../cs-theory/14-complexity-reductions/) | 定理条件和反例；实现仍在本关和 C |
| 07 数据库 | [集合、关系与函数](../cs-theory/02-sets-relations-functions/) | 数学关系；不覆盖 SQL 的 NULL |

## 资料索引 {#_4}

下面按章汇总各章资料索引里已经列出的链接。

**计算机组成**

- [Computer Systems: A Programmer's Perspective（CS:APP）](https://csapp.cs.cmu.edu/) — 从程序员视角讲计算机系统的经典教材，第 2、3、6 章对应本关（第 3 版，教材付费，配套实验免费）
- [CS 61C: Great Ideas in Computer Architecture](https://cs61c.org/) — 伯克利计算机体系结构课，讲 C、数的表示、RISC-V、缓存，课件公开（英文）
- [Nand2Tetris](https://www.nand2tetris.org/) — 从逻辑门一路搭到计算机和操作系统的项目制课程，免费（英文）
- [Compiler Explorer](https://godbolt.org/) — 在线查看 C 代码编译出的汇编，支持多种编译器和架构
- [Crash Course Computer Science](https://www.youtube.com/playlist?list=PL8dPuuaLjXtNlUrzyH5r6jN9ulIgZBpdo) — 第 1–10 集讲电路、二进制、CPU、内存，适合入门前热身（英文）

**操作系统**

- [Operating Systems: Three Easy Pieces（OSTEP）](https://pages.cs.wisc.edu/~remzi/OSTEP/) — 免费在线操作系统教材，按虚拟化、并发、持久化三部分讲，示例用 C（英文；中文版书名《操作系统导论》，人民邮电出版社）
- [MIT 6.1810: Operating System Engineering](https://pdos.csail.mit.edu/6.1810/) — MIT 操作系统课，基于教学系统 xv6 动手改内核，适合学完入门后进阶（英文）
- [CS:APP](https://csapp.cs.cmu.edu/) — 第 8 章异常控制流（进程、信号）、第 9 章虚拟内存、第 12 章并发编程（教材付费）
- [Linux man pages（man7.org）](https://man7.org/linux/man-pages/) — `fork(2)`、`execve(2)`、`pthread_create(3)` 等系统调用和库函数的权威手册（英文）
- [MIT Missing Semester](https://missing.csail.mit.edu/) — 其中「命令行环境」一讲演示了作业控制、信号和进程管理（[中文翻译](https://missing-semester-cn.github.io/)）

**Linux 与 Shell**

- [The Linux Command Line](https://linuxcommand.org/tlcl.php) — William Shotts 著，系统讲解 Shell 与常用命令的免费电子书（英文）
- [MIT Missing Semester](https://missing.csail.mit.edu/) — 「Shell 工具与脚本」「命令行环境」等讲，专讲课堂上不教的工具技能（[中文翻译](https://missing-semester-cn.github.io/)）
- [GNU Bash 参考手册](https://www.gnu.org/software/bash/manual/) — Bash 官方手册，查语法细节的权威来源（英文）
- [ShellCheck](https://www.shellcheck.net/) — Shell 脚本静态检查工具，可在线粘贴检查，也能本地安装
- [explainshell](https://explainshell.com/) — 粘贴一条命令，逐段解释各个选项的含义（英文）
- [安装 WSL](https://learn.microsoft.com/zh-cn/windows/wsl/install) — 微软官方中文文档，在 Windows 上获得 Linux 环境

**Git 版本控制**

- [Pro Git 中文版](https://git-scm.com/book/zh/v2) — Git 官方推荐的免费书，第 1–3 章覆盖本关全部内容
- [Learn Git Branching](https://learngitbranching.js.org/?locale=zh_CN) — 可视化练习分支、合并、变基，支持中文
- [GitHub 快速入门：Hello World](https://docs.github.com/zh/get-started/start-your-journey/hello-world) — GitHub 官方中文教程，走通仓库、分支、PR 流程
- [Git 官方文档](https://git-scm.com/docs) — 所有 Git 命令的参考手册（英文）
- [Oh Shit, Git!?!](https://ohshitgit.com/) — 常见翻车场景和对应的补救命令（英文）

**计算机网络**

- [Computer Networking: A Top-Down Approach](https://gaia.cs.umass.edu/kurose_ross/index.php) — Kurose 与 Ross 的经典教材官网，提供免费课件、视频和交互练习（英文；中文版书名《计算机网络：自顶向下方法》）
- [MDN：HTTP 概述](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Guides/Overview) — Mozilla 的中文 HTTP 教程，覆盖报文、方法、状态码、缓存与 Cookie
- [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/) — 用 C 和套接字 API 写网络程序的免费经典教程（英文）
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) — HTTP 方法、状态码、头部的权威定义，遇到细节问题时查阅（英文）
- [RFC 9293: Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293) — 2022 年发布的 TCP 规范，整合了此前分散的多份 RFC（英文）

**数据结构与算法**

- [Hello 算法](https://github.com/krahets/hello-algo) — 开源的中文动画图解数据结构与算法教程，提供 C 等十余种语言的代码
- [VisuAlgo](https://visualgo.net/zh) — 新加坡国立大学制作的数据结构与算法可视化网站，支持中文
- [CS50x Week 3: Algorithms](https://cs50.harvard.edu/x/weeks/3/) — 哈佛 CS50 用 C 讲查找、排序和复杂度；Week 5 讲链表、树、哈希表（英文）
- [Algorithms, 4th Edition](https://algs4.cs.princeton.edu/) — 普林斯顿 Sedgewick 教材的配套网站，讲解与代码免费（英文，代码为 Java）
- [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) — MIT 开放课程，讲义、视频、习题免费（英文）

**数据库基础**

- [SQLBolt](https://sqlbolt.com/) — 浏览器里的交互式 SQL 入门练习，每课一个知识点（英文）
- [SQLite 官方文档：SQL 语法](https://www.sqlite.org/lang.html) — SQLite 支持的全部 SQL 语句与函数（英文）
- [PostgreSQL 官方教程](https://www.postgresql.org/docs/current/tutorial.html) — 从建表、查询到事务的入门教程，学完 SQLite 后迁移到服务器数据库时阅读（英文）
- [Use The Index, Luke!](https://use-the-index-luke.com/) — 面向开发者讲解 SQL 索引原理与优化的免费网站（英文）
- [CMU 15-445 Database Systems](https://15445.courses.cs.cmu.edu/) — 卡内基梅隆大学数据库系统课，讲存储、索引、事务的实现，适合进阶（英文）
- [CS50x Week 7: SQL](https://cs50.harvard.edu/x/weeks/7/) — 哈佛 CS50 的 SQL 一周，用 SQLite 讲查询、关系与 SQL 注入（英文）

