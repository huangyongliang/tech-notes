# Java 技术栈 {#java-java-stack}

Java 语言、JVM 和主流生态（Spring、持久层、构建与测试）的学习笔记。以最新 LTS（JDK 25）为基准，兼顾 8 / 11 / 17 / 21 的差异，按学习顺序排列，也可以当速查手册用。

> 相关主题：[编程](../programming/) · [Web](../web/) · [系统](../systems/) · [微服务](../microservices/)

三条带按这个顺序排列：语言、平台、生态。刚接触 Java 时从语言带进入。已经会写 Java 的人可以从平台带或生态带读起，不必先读完 01 和 02。

## 学习路径 {#_1}

```mermaid
flowchart LR
  subgraph S1[语言 Language]
    direction TB
    A[语言基础与新特性] --> B[集合框架] --> C[异常、泛型、反射与注解] --> D[输入输出]
  end
  subgraph S2[平台 Platform]
    direction TB
    E[并发] --> F[Java 虚拟机] --> G[构建工具] --> H[测试]
  end
  subgraph S3[生态 Ecosystem]
    direction TB
    I[Spring 框架] --> J[持久层] --> K[性能与诊断] --> L[生态与新趋势]
  end
  S1 --> S2 --> S3
```

## 子目录 {#_2}

| # | 子目录 | 内容 | 状态 |
|---|--------|------|------|
| 01 | [语言基础与新特性](01-language-basics/) | 语法与新特性（8 → 11 → 17 → 21 → 25 LTS） | 🟡 |
| 02 | [集合框架](02-collections/) | 集合框架与选型 | 🟡 |
| 03 | [异常、泛型、反射与注解](03-core-advanced/) | 异常、泛型、反射、注解 | 🟢 |
| 04 | [IO 与 NIO](04-io-nio/) | IO / NIO / NIO.2 / HttpClient | 🟢 |
| 05 | [并发](05-concurrency/) | 并发、线程池、虚拟线程 | 🟢 |
| 06 | [Java 虚拟机](06-jvm/) | 内存模型、GC、类加载、调优工具 | 🟢 |
| 07 | [构建工具](07-build-tools/) | Maven / Gradle | 🟢 |
| 08 | [测试](08-testing/) | JUnit 5 / Mockito / Testcontainers | 🟢 |
| 09 | [Spring 框架](09-spring/) | Spring Framework / Boot / Cloud | 🟢 |
| 10 | [持久层](10-persistence/) | JDBC / MyBatis / JPA / 事务 | 🟢 |
| 11 | [性能与诊断](11-performance-diagnostics/) | 性能分析与线上排障 | 🟢 |
| 12 | [生态与新趋势](12-ecosystem-trends/) | GraalVM、Valhalla、Panama、Leyden | 🟢 |
🟢 已完成 · 🟡 搭建中 · ⚪ 待开始

## 版本基线（2026-11） {#2026-11}

> [!WARNING]
> 版本信息有时效，更新时同时改这里的日期。

- JDK：最新 LTS 为 JDK 25；最新功能版本为 JDK 27。对照的是 [Oracle Java SE Support Roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html)（页面标注 Updated October 20, 2026）：8、11、17、21、25 是 LTS，27 是 non-LTS，下一个计划中的 LTS 是 29。
- Spring Boot：当前版本以 [Spring Boot 项目页](https://spring.io/projects/spring-boot) 为准。这次打开的页面和原先的补丁号、依赖基线对不上，那些数字不写在这里。
- Spring Cloud：当前发行列车以 [Spring Cloud 项目页](https://spring.io/projects/spring-cloud) 为准。这次打开的页面标题和原先的补丁号对不上，那个数字不写在这里。

## 资料索引 {#_3}

下面按章汇总各章资料索引里已经列出的链接。

**语言基础与新特性**

- [Java Language Changes（JDK 25）](https://docs.oracle.com/en/java/javase/25/language/java-language-changes-release.html) — Oracle 按版本整理的语言变更，对应当前 LTS 基线
- [JEP 395: Records](https://openjdk.org/jeps/395) — `record` 正式说明
- [JEP 409: Sealed Classes](https://openjdk.org/jeps/409) — `sealed` / `permits` 正式说明
- [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441) — 模式匹配 `switch`（JDK 21）
- [JEP 394: Pattern Matching for instanceof](https://openjdk.org/jeps/394) — `instanceof` 模式匹配
- [JEP 378: Text Blocks](https://openjdk.org/jeps/378) — 文本块
- [JLS：Record Declarations](https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html#jls-8.10) — 语言规范里的 `record` 定义

**集合框架**

- [The Collections Framework](https://docs.oracle.com/javase/tutorial/collections/index.html) — Oracle Java 教程里的集合总览
- [HashMap（JDK 21 Javadoc）](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html) — 公开 API；树化阈值 8 与表长 64 不写在这份文档里
- [HashMap.java（jdk-21.0.12-ga）](https://github.com/openjdk/jdk21u/blob/jdk-21.0.12-ga/src/java.base/share/classes/java/util/HashMap.java#L260) — `TREEIFY_THRESHOLD`、`MIN_TREEIFY_CAPACITY` 与 `putVal` 的实现
- [JEP 431: Sequenced Collections](https://openjdk.org/jeps/431) — `getFirst` / `reversed` 的正式说明
- [SequencedCollection（JDK 21 Javadoc）](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/SequencedCollection.html) — 统一接口
- [Algorithms, 4th Edition](https://algs4.cs.princeton.edu/home/) — 普林斯顿 COS 226 教材站点，用 Java 讲数据结构和算法
- [COS 226 Syllabus（Fall 2024）](https://www.cs.princeton.edu/courses/archive/fall24/cos226/) — 普林斯顿公开课纲，Java 数据结构与算法；页面可直接阅读，不经过登录

**异常、泛型、反射与注解**

- [JLS 11.1.1：The Kinds of Exceptions](https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.1.1) — 受检异常是除 `RuntimeException`、`Error` 及其子类以外的异常类。JDK 25。
- [JLS 11.2.3：Exception Checking](https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.3) — 方法体能抛出的受检异常必须写进 `throws`，否则是编译期错误。
- [JLS 4.6：Type Erasure](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.6) — 类型参数被擦除。运行时没有单独的 `List<String>`。
- [JLS 4.7：Reifiable Types](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.7) — 带具体类型参数的 `List<String>` 不是可具体化类型。
- [JLS 15.20.2：The instanceof Operator](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2) — 类型比较的编译期规则是 checked cast compatible（§5.5）。Java SE 16 起不再要求右侧可具体化。`List<Integer>` 对 `ArrayList<Integer>` 合法；对 `ArrayList<String>` 或 `ArrayList<Object>` 没有转换，所以是编译期错误。
- [JLS 15.9.1](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.9.1) — 被实例化的名字必须指向类或接口。类型变量 `T` 不能 `new T()`。
- [JLS 4.5.1：Type Arguments](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.5.1) — 通配符表示只掌握类型参数的一部分。只读或只写的使用条件来自这份部分了解。
- [`java.lang.reflect`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/reflect/package-summary.html) — 运行时读取仍被保留的字段、方法和注解。
- [`MethodHandles.Lookup`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/invoke/MethodHandles.Lookup.html) — 访问检查发生在创建句柄时，调用句柄时不再做这次检查。
- [`RetentionPolicy`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/annotation/RetentionPolicy.html) — `SOURCE`、`CLASS`、`RUNTIME` 各活到哪一层。`CLASS` 不保证运行时还能被反射读到。
- [Java 02 集合](02-collections/) — 通配符用在集合参数上时的选型。
- [编程 03 类型系统](../programming/03-types/) — 检查发生在何时。本页不重讲健全性。
- [Java 09 Spring](09-spring/) — 框架怎样使用注解，以后再写。

**IO 与 NIO**

- [`Buffer`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/Buffer.html) — `flip()` 先把 `limit` 设为当前 `position`，再把 `position` 设为 0。JDK 25。
- [`Channel`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/channels/Channel.html) — 一条打开的连接，通向文件、套接字或设备，用来读或写。
- [`Selector`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/channels/Selector.html) — 多个 `SelectableChannel` 的多路复用器。一条线程等待多个通道就绪，靠的是它。
- [`Path`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html) 与 [`Files`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html) — 文件合同。`readString` 把文件的全部内容读成一个字符串。
- [`HttpClient`](https://docs.oracle.com/en/java/javase/25/docs/api/java.net.http/java/net/http/HttpClient.html) — `send` 在必要时阻塞到拿到响应；`sendAsync` 返回 `CompletableFuture`。
- [`HttpRequest`](https://docs.oracle.com/en/java/javase/25/docs/api/java.net.http/java/net/http/HttpRequest.html) — `timeout` 决定这次等待可以持续多久。
- [计算机基础 05](../cs-basics/05-networking/) — 报文和 TLS。本页不重讲。
- [Java 05 并发](05-concurrency/) — 异步完成和虚拟线程下的阻塞。
- [编程 04](../programming/04-evaluation-memory/) — 对象和存储不是同一层。缓冲区是游标加存储。

**并发**

- [JLS 17.4：Memory Model（JDK 25）](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.4) — happens-before 的定义。监视器的解锁先于之后对同一监视器的加锁；`volatile` 写先于之后对同一变量的读；`start` 先于新线程里的动作；线程里的动作先于其他线程从 `join` 成功返回。
- [编程 04](../programming/04-evaluation-memory/) — 数据竞争和「垃圾回收不建立 happens-before」。本页只补 Java 的建边方式。
- [`ThreadPoolExecutor`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ThreadPoolExecutor.html) — 核心线程数、最大线程数、队列和空闲存活时间，是平台线程的占用和排队合同。
- [`AbstractQueuedSynchronizer`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/AbstractQueuedSynchronizer.html) — 阻塞锁和相关同步器共用的等待队列框架。
- [`CompletableFuture`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html) — `thenCombine` 在两个独立结果都完成后合并。
- [JEP 444](https://openjdk.org/jeps/444) — 虚拟线程，JDK 21，Closed / Delivered。阻塞任务不必各占一条平台线程。创建便宜，一般不放进池里复用。
- [JEP 491](https://openjdk.org/jeps/491) — JDK 24，Closed / Delivered。`synchronized` 内阻塞在绝大多数情况下不再 pinning。Future Work 列出类加载和类初始化等剩余情形；诊断一节写明本地方法或外部函数回调后再阻塞仍会 pinning。
- [JEP 506](https://openjdk.org/jeps/506) — 作用域值，JDK 25，Closed / Delivered。不可变，生命周期随作用域结束。
- [JEP 533](https://openjdk.org/jeps/533) — 结构化并发，JDK 27 的第七次预览。不是 25 或 27 的平台保证。本页不教该 API。
- [JEP 543](https://openjdk.org/jeps/543) — 状态 Integrated，Release 28。JDK 28 尚未 GA，不得写成已交付。
- [Java 04](04-io-nio/) — 阻塞等待和 `sendAsync`。
- [Java 06](06-jvm/) — 运行时实现这些合同，不重讲 happens-before 的定义。

**Java 虚拟机**

- [JVMS 2.5：Run-Time Data Areas（JDK 25）](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-2.html#jvms-2.5) — 每条线程有自己的程序计数器和私有的虚拟机栈。本地方法栈若提供，通常按线程分配。堆和方法区由所有线程共享。
- [JVMS 5.3：Creation and Loading](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-5.html#jvms-5.3) — 类由定义加载器创建。双亲委派本身不是这条规则。
- [`ClassLoader`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ClassLoader.html) — `loadClass` 的默认策略是先委派父加载器。自定义加载器可以不这么做。
- [JEP 523](https://openjdk.org/jeps/523) — JDK 27，Closed / Delivered。G1 成为所有环境的默认收集器。
- [JEP 189](https://openjdk.org/jeps/189) — Shenandoah，Closed / Delivered，Release 12。停顿不随堆大小改变。
- [JEP 439](https://openjdk.org/jeps/439) — JDK 21，分代 ZGC。要保住的性质包括停顿不超过 1 毫秒，以及从几百 MB 到数 TB 的堆。
- [JEP 474](https://openjdk.org/jeps/474) — JDK 23，分代模式成为 ZGC 默认。
- [JEP 490](https://openjdk.org/jeps/490) — JDK 24，移除非分代 ZGC。
- [JEP 521](https://openjdk.org/jeps/521) — JDK 25，分代 Shenandoah 成为产品特性，默认仍是单代。
- [JEP 535](https://openjdk.org/jeps/535) — 状态 Targeted，Release 28，尚未 GA。不得写成当前默认。
- [Java 05](05-concurrency/) — happens-before 的 Java 建边方式。本页不重讲。
- [编程 04](../programming/04-evaluation-memory/) — 垃圾回收不建立 happens-before。
- [`jstat`](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jstat.html) — 按间隔采样各代占用，含 metaspace。手册注明该命令是实验性的、不受支持。
- [`jcmd`](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jcmd.html) — 向正在运行的虚拟机发送诊断命令。
- [`jdk.jfr`](https://docs.oracle.com/en/java/javase/25/docs/api/jdk.jfr/jdk/jfr/package-summary.html) — Flight Recorder 把数据记成带时间戳的事件。
- [JDK Mission Control](https://www.oracle.com/java/technologies/jdk-mission-control.html) — 与 Flight Recorder 配成持续收集、事后查看的工具链。操作步骤在 Java 11。
- [Java 11](11-performance-diagnostics/) — 排障和调参。本页只点名工具观察哪一类事实。

**构建工具**

- [Maven 构建生命周期](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html) — default、clean、site 三条内建生命周期。调用某个阶段，会按顺序执行到该阶段为止。`package` 在 `install` 之前。
- [Maven 依赖机制](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html) — `import` 只用于 `dependencyManagement` 中的 `pom`，引进对方的版本管理。多个版本时取最近定义；同深度时先声明的优先。显式声明版本可以盖过传递依赖。
- [Maven 下载页](https://maven.apache.org/download.cgi) — 2026-11-12：推荐稳定版是 3.10.0，上一稳定小版本是 3.9.16。4.0.0-rc-7 为 Preview，官方写明 NOT safe for production use。
- [Gradle Java Library 插件](https://docs.gradle.org/current/userguide/java_library_plugin.html) — 当前文档为 9.9.1。`api` 进入下游编译类路径，`implementation` 不进入。
- [Gradle 版本冲突](https://docs.gradle.org/current/userguide/dependency_constraints_conflicts.html) — 图里出现多个版本时，默认取较高的那个。
- [Gradle 增量构建](https://docs.gradle.org/current/userguide/incremental_build.html) 与 [构建缓存](https://docs.gradle.org/current/userguide/build_cache.html) — 相同输入可以不重做。这不是「一定更快」。
- [Gradle 发布页](https://gradle.org/releases/) — 2026-11-12：9.x 主线是 9.9.1（2026-11-10）。8.14.7（2026-11-11）是 8.x 安全补丁，不是最新主线。
- [Spring Boot 4.0 发行说明](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes) — 支持用 Gradle 9 构建，并保留 Gradle 8.14 及以上。
- [Java 08 测试](08-testing/) — `test` 阶段跑到的测试证明了哪一层。
- [软件工程 04](../software-engineering/04-verification/) — 一次检查的效力边界。
- [DevOps 03](../devops/03-promotion-gating/) — 流水线把构建和测试收成门禁。本页不写 CI 配置。

**测试**

- [JUnit 6](https://junit.org/junit5/) — 当前世代是 JUnit 6，要求 Java 17 或更高。junit.org 的框架入口仍放在这条路径下。
- [JUnit 用户指南 6.1.3](https://docs.junit.org/current/user-guide/) — 上游当前指南。含 Jupiter 的 `@Test`、`@Nested`、参数化测试，以及已弃用、只用于迁移的 Vintage。Boot 4.1.2 管理的是 JUnit 6.0.3，不是这份指南的 6.1.3。
- [Spring Boot 依赖坐标](https://docs.spring.io/spring-boot/appendix/dependency-versions/coordinates.html) — 2026-11-12 的当前文档，对应 Boot 4.1.2 管理的构件：JUnit 6.0.3、Mockito 5.23.0、AssertJ 3.27.7、Testcontainers 2.0.5。
- [Mockito 5.23.0](https://javadoc.io/doc/org.mockito/mockito-core/5.23.0/org.mockito/org/mockito/Mockito.html) — `when` 打桩，`verify` 核对调用。版本对齐 Boot 管理的 5.23.0，不是上游另发的更新补丁。
- [AssertJ](https://assertj.github.io/doc/) — 把断言写成可读的句子。本页不巡览 API。
- [Testcontainers](https://java.testcontainers.org/) — 在测试里启动真实依赖。Boot 4.x 这一线是 2.x。
- [Spring Boot 测试](https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html) — `@SpringBootTest` 拉起应用上下文；`@WebMvcTest` 与 `@DataJpaTest` 只加载对应切片。
- [软件工程 04](../software-engineering/04-verification/) — 没跑到的行为没有被这次测试证明。
- [微服务 15](../microservices/15-testing/) — 分层写法。本页不重写金字塔。
- [DevOps 03](../devops/03-promotion-gating/) — 门禁把测试当作哪一种证据。
- [Java 09](09-spring/) 与 [Java 10](10-persistence/) — 切片所针对的 Web 层和持久层。

**Spring 框架**

- [Spring Boot 4.0 发行说明](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes) — Boot 4.0 起基于 Framework 7.0、Security 7.0、Jackson 3.0。Jackson 2 以弃用形式保留。
- [Spring Boot 4.1 发行说明](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes) — 4.1.0 起管理 Security 7.1、Hibernate 7.4，Framework 仍是 7.0.x。
- [Boot 依赖坐标](https://docs.spring.io/spring-boot/appendix/dependency-versions/coordinates.html) — 2026-11-12 当前文档，对应 4.1.2 管理的构件：Framework 7.0.10、Security 7.1.2、`tools.jackson` 3.1.7。项目页标题仍可能显示 Framework 7.0.8，那个补丁号不是这里的管理版本。
- [Spring Framework 项目页](https://spring.io/projects/spring-framework) — 2026-11-12 标题仍是 7.0.8。7.1 的 RC 不是当前默认。正文钉的是 Framework 7.0。
- [声明式事务](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) — 只有从外部经过代理进来的调用才会被拦截。自调用不会开始那段事务。
- [理解 AOP 代理](https://docs.spring.io/spring-framework/reference/core/aop/proxying.html) — 代理模型的适用条件。
- [`ConditionalOnMissingBean`](https://docs.spring.io/spring-boot/api/java/org/springframework/boot/autoconfigure/condition/ConditionalOnMissingBean.html) — 用户已经定义同类型 Bean 时，自动配置让位。
- [Spring Boot 自动配置](https://docs.spring.io/spring-boot/reference/using/auto-configuration.html) — 条件决定配置是否生效。
- [Spring Cloud](https://spring.io/projects/spring-cloud) — 2026-11-12 标题为 2025.1.4。2025.1.x（Oakwood）适配 Boot 4.0.x 和 4.1.x，从 2025.1.2 起支持 4.1.x。2025.0.x 是 Northfields。
- [Java 03](03-core-advanced/) — 注解的保留期，以及运行时反射或代理这条路径。
- [Java 04](04-io-nio/) 与 [Java 05](05-concurrency/) — 阻塞、就绪、虚拟线程。
- [Web 03](../web/03-request-handling/) — HTTP 语义。本页只写 MVC / WebFlux 的实现合同。
- [计算机基础 05](../cs-basics/05-networking/) — 报文和状态码。
- [Java 08](08-testing/) — 切片测试对准哪一层。
- [Java 10](10-persistence/) — `@Transactional` 的传播、回滚和自调用失效。
- [Java 11](11-performance-diagnostics/) — Actuator 之外的排障。
- [微服务 03](../microservices/03-discovery-config/)、[04](../microservices/04-communication/)、[05](../microservices/05-resilience/) — 发现、通信和容错。本页不写这些实践。

**持久层**

- [`PreparedStatement`](https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/PreparedStatement.html) — 预编译 SQL，参数单独绑定。JDK 25。
- [HikariCP](https://github.com/brettwooldridge/HikariCP) — JDBC 连接池。Boot 4.1.2 管理的是 7.0.2，见下面的坐标页。本页不写池参数。
- [MyBatis 映射](https://mybatis.org/mybatis-3/sqlmap-xml.html) — `#{}` 生成 `PreparedStatement` 占位符；`${}` 把字符串原样替进语句。
- [Jakarta Persistence 3.2](https://jakarta.ee/specifications/persistence/3.2/jakarta-persistence-spec-3.2.html) — 第 3.2 节：new、managed、detached、removed。removed 会在事务提交时从数据库删除。
- [Hibernate 7.4 导论：持久化上下文](https://docs.hibernate.org/orm/7.4/introduction/html_single/Hibernate_Introduction.html#persistence-contexts) — 相对一个上下文的 transient、persistent、detached。
- [Hibernate 7.4 导论：实体图](https://docs.hibernate.org/orm/7.4/introduction/html_single/Hibernate_Introduction.html#entity-graph) — 需要关联时可以指定一次性取出的图，而不是默认按条再查。
- [Hibernate ORM 发布页](https://hibernate.org/orm/releases/) — 2026-11-12：稳定线 7.4 的上游最新是 7.4.15.Final（Jakarta Persistence 3.2）。8.0 仍是开发版（Jakarta Persistence 4.0）。Boot 管理的是 7.4.13.Final，不是上游最新补丁，也不是 8.0。
- [`Propagation`](https://docs.spring.io/spring-framework/docs/7.0.10/javadoc-api/org/springframework/transaction/annotation/Propagation.html) — `REQUIRED` 加入当前事务，没有则新建。`REQUIRES_NEW` 新建事务，并挂起已有事务。版本对齐 Boot 4.1.2 管理的 Framework 7.0.10。
- [声明式事务](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) — 默认只有 `RuntimeException` 和 `Error` 回滚，受检异常不回滚。`rollbackFor` 可以改某次事务。`@EnableTransactionManagement(rollbackOn = ALL_EXCEPTIONS)` 改的是可切换的全局默认。自调用不经过代理。
- [Boot 依赖坐标](https://docs.spring.io/spring-boot/appendix/dependency-versions/coordinates.html) — 2026-11-12：Hibernate 7.4.13.Final、HikariCP 7.0.2、Jakarta Persistence 3.2.0。
- [Java 03](03-core-advanced/) — 受检异常必须被承认。这不等于 Spring 回滚。
- [Java 09](09-spring/) — 代理与同类自调用。
- [计算机基础 07](../cs-basics/07-databases/) — SQL 和事务的一般事实。
- [Java 06](06-jvm/) — 堆和线程私有存储。实体状态不是这套分区。
- [Java 11](11-performance-diagnostics/) — 慢查询和连接泄漏的排障。
- [微服务 09](../microservices/09-database-sharding/) — 分库分表。本页只写单库上的映射和本地事务。

**性能与诊断**

- [JDK 25 `jcmd` 手册](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jcmd.html) — 2026-11-13：`Thread.print` 与 `Thread.dump_to_file` 的 Impact 为 Medium，后者 `-format` 为 `plain` 或 `json`。`GC.heap_dump` 的 Impact 为 High，除非 `-all` 会请求 Full GC。`JFR.start` 的 `default.jfc` 适合持续记录，`profile.jfc` 开销更大、只适合短时间。`JFR.dump` 与 `JFR.start` 的 `path-to-gc-roots` 对找泄漏有用，收集会让应用短暂停顿。
- [`jdk.jfr` 包说明（JDK 25）](https://docs.oracle.com/en/java/javase/25/docs/api/jdk.jfr/jdk/jfr/package-summary.html) — 事件有时间戳、持续时间和载荷。可用 `jcmd` 或 `FlightRecorderMXBean` 控制。
- [Java Flight Recorder API Programmer’s Guide（JDK 25）](https://docs.oracle.com/en/java/javase/25/jfapi/) — 同一套事件记录的编程说明。本页不展开 API。
- [JEP 536](https://openjdk.org/jeps/536) — JDK 27，Closed / Delivered。进程内脱敏，默认把命中过滤器的命令行、环境变量和系统属性记成 `[REDACTED]`。不是 JDK 25 的行为。
- [JDK Mission Control](https://www.oracle.com/java/technologies/jdk-mission-control.html) — 产品页仍以 JMC 9 的发行说明为入口。2026-11-13：`openjdk/jmc` 仓库标签最新的 GA 是 `9.1.2-ga`。不要把开发提交里的 10.0.0 写成已发布。
- [Eclipse MAT](https://eclipse.dev/mat/) 与 [下载页](https://eclipse.dev/mat/download/) — 2026-11-13：1.17.0，日期 2026-06-10。独立包最低 Java 21。正文只钉 1.17 这条线。
- [async-profiler](https://github.com/async-profiler/async-profiler) — README 写明稳定版 4.6，并用 AsyncGetCallTrace 与 perf_events，不承受安全点偏差。[v4.6](https://github.com/async-profiler/async-profiler/releases/tag/v4.6)（2026-10-19）含对 JEP 401 值类分配的跟踪。同页的 nightly 是预发布，不是稳定版。
- [Arthas 下载](https://arthas.aliyun.com/en/doc/download.html) 与 [4.3.5 发行说明](https://github.com/alibaba/arthas/releases/tag/arthas-all-4.3.5) — 2026-11-13：页面与 Maven `com.taobao.arthas:arthas-packaging` 的 `release` 都是 4.3.5（2026-08-31）。README 写明 4.x 支持 JDK 8+，包括 JDK 25。正文只钉 4.3.x。
- [OpenJDK JMH](https://openjdk.org/projects/code-tools/jmh/) — 正式版 1.37。Maven Central `org.openjdk.jmh:jmh-core` 的 `latest` / `release` 均为 1.37，`lastUpdated` 2023-08-03。
- [`jstat`](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jstat.html) — 实验性、不受支持。不是本页的首选入口。
- [Java 06](06-jvm/) — 运行时区域和收集器目标。本页不重写。
- [Java 05](05-concurrency/) — 虚拟线程与 pinning。结构化并发的预览纪律也在那里。
- [Java 09](09-spring/) — Actuator 是观察面。
- [Java 10](10-persistence/) — 慢查询和连接泄漏的排障交到本页。
- [Java 08](08-testing/) — 一次测试证明了哪一层。JMH 不是那一课。

**生态与新趋势**

- [GraalVM Native Image](https://www.graalvm.org/latest/reference-manual/native-image/) — 2026-11-13：构建在闭合世界假设下进行。分析是静态的，并不运行应用。
- [Spring Boot：Introducing GraalVM Native Images](https://docs.spring.io/spring-boot/reference/packaging/native-image/introducing-graalvm-native-images.html) — 必须告知反射、资源、序列化和动态代理。类路径在构建期固定。生成的提示包括 `reflect-config.json` 与 `jni-config.json`。
- [Spring Framework AOT](https://docs.spring.io/spring-framework/reference/core/aot.html) — 生成源码、代理字节码，以及反射、资源、序列化和 JDK 代理的 `RuntimeHints`。重点是 Native Image 部署。`spring.aot.enabled=true` 可在 JVM 上启用，构建期决定会被写死，包括当时打开的 profile。
- [GraalVM 发行日历](https://www.graalvm.org/release-calendar/) — 2026-11-13：当前功能发行是 2026-11-03 的 25.5.5.0.3（Oracle 与 Community Edition）。25.6.5.1 计划 2026-11-24，当日尚未发布。正文只钉 25.5。
- [Oracle Java SE Support Roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) — 页面标注 Updated October 20, 2026。25 为现行 LTS，27 为当前功能发行，28 计划 2027-03，下一个计划中的 LTS 是 29（2027-09）。GraalVM for JDK 24 是最后一个作为 Java SE Products 一部分获得许可和支持的 GraalVM 版本。
- [Project Valhalla](https://openjdk.org/projects/valhalla/) 与 [JEP 401](https://openjdk.org/jeps/401) — 2026-08：JEP 401 与 JEP 539 已集成并将包含在 JDK 28。JEP 401 状态 Integrated，Release 28，预览特性，默认关闭。
- [JEP 454](https://openjdk.org/jeps/454) 与 [Project Panama](https://openjdk.org/projects/panama/) — FFM API，Closed / Delivered，JDK 22，包 `java.lang.foreign`。非目标包括从头文件机械生成绑定。`jextract` 不在这次交付里。
- [JEP 537](https://openjdk.org/jeps/537) — Vector API，JDK 27 的第十二次孵化。不是 FFM 的状态。
- [Project Leyden](https://openjdk.org/projects/leyden/) — 进行中的是 JEP 544（JDK 28）。已交付 483（24）、514（25）、515（25）、516（26）。
- [JEP 483](https://openjdk.org/jeps/483)、[JEP 514](https://openjdk.org/jeps/514)、[JEP 515](https://openjdk.org/jeps/515)、[JEP 516](https://openjdk.org/jeps/516)、[JEP 544](https://openjdk.org/jeps/544) — 483 / 514 / 515 / 516 为 Closed / Delivered，发行版分别是 24、25、25、26。514 增加 `-XX:AOTCacheOutput`。544 状态 Completed，Release 28，页面 Updated 2026/11/11。28 尚未 GA。
- [Project Amber](https://openjdk.org/projects/amber/) — 已交付的语言特性回链 Java 01。进行中的包括原始类型模式和 JEP 468。
- [JEP 532](https://openjdk.org/jeps/532) — JDK 27 第五次预览，Closed / Delivered，仍须 `--enable-preview`。
- [JEP 468](https://openjdk.org/jeps/468) — Derived Record Creation，状态 Candidate。尚未进入某发行版。
- [JDK 项目发行列表](https://openjdk.org/projects/jdk/)、[JDK 27](https://openjdk.org/projects/jdk/27/)、[JDK 28](https://openjdk.org/projects/jdk/28/) — 2026-11-13：27 于 2026-09-15 GA；28 仍在开发，GA 计划 2027-03-09。28 已定向的特性包括 JEP 401、543、544，都还不是当前平台保证。
- [JEP 533](https://openjdk.org/jeps/533) 与 [JEP 543](https://openjdk.org/jeps/543) — 533 是 JDK 27 的第七次预览。543 状态 Integrated，提议在 JDK 28 定稿。API 与纪律见 Java 05，本页不展开。
- [Java 01](01-language-basics/) — 已交付的 Amber 语法。
- [Java 05](05-concurrency/) — 结构化并发仍是预览。
- [Java 06](06-jvm/) — 收集器与可观察的运行时事实。Leyden 不改那份合同。
- [Java 09](09-spring/) — 装配与 Actuator。AOT 与 Native Image 不在那一页展开。
- [Java 11](11-performance-diagnostics/) — 测量告诉你什么。本页不写排障步骤。

