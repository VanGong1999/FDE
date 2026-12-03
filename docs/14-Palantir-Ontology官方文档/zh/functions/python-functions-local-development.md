<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/python-functions-local-development/
  原文标题: Documentation | Python > Local development
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 本地开发

你可以在本地对 Python 函数代码仓库进行开发，从而在自定义环境中快速迭代。

## 为 Python 函数代码仓库设置本地开发环境

### 克隆代码仓库

1. 在代码仓库的菜单栏中，选择 **在本地工作** 打开对话框并复制提供的代码仓库 URL。 <br><br>
    <br><br>
    <br><br>

2. 使用命令行，在本地计算机上选择的目录中运行 `git clone <URI>`。然后使用 `cd` 命令导航到该代码仓库。

### 限制

* 为克隆授予的令牌有效期较短且为只读，但可以将其推送回代码仓库。
* 无论是要发布构建产物，还是希望运行检查或构建，你仍需将更改推送到 Foundry。

## 设置开发环境

### 前置条件

* 确保已安装 Java 21，并且环境变量 `JAVA_HOME` 指向正确的 Java 安装位置。Java 21 可从 [Oracle 网站 ↗](https://www.oracle.com/java/technologies/downloads/#java21) 下载。

:::callout{theme="neutral"}
根据操作系统设置 `JAVA_HOME` 环境变量：

* Windows：在 PowerShell 中运行 `SETX JAVA_HOME -m "<java-home-dir>"`。这会修改系统环境变量，更改生效前需要重启 shell。或者，你可以运行 ` [System.Environment]::SetEnvironmentVariable("JAVA_HOME", "<java-home-dir>")`，在当前运行中的进程内设置 `JAVA_HOME`。
* Linux 或 macOS：运行 `export JAVA_HOME=<java-home-dir>`。
:::

* 确保按照 [此处](/docs/foundry/code-repositories/repository-upgrades/#manual-branch-upgrade) 所述步骤，将代码仓库升级至最新模板版本。
* 确保未设置环境变量 `CI`、`JEMMA` 和 `CA`。
* 如果在 Apple 芯片版 Mac 上运行，请确保已安装 [Rosetta 2 ↗](https://developer.apple.com/documentation/apple-silicon/about-the-rosetta-translation-environment)。可以通过在终端中运行 `/usr/sbin/softwareupdate --install-rosetta --agree-to-license` 来安装 Rosetta 2。

:::callout{theme="warning" title="模板版本错误"}
如果 `./gradlew` 命令失败并出现类似以下内容的错误，则说明你的代码仓库使用的是过时的模板版本：

```
A problem occurred evaluating project ':transforms-python'.
> Failed to apply plugin class 'com.palantir.transforms.lang.python.gradle.ModelTrainingPlugin'.
   > Could not create task ':transforms-python:createCondaPackLayer'.
      > Task with name 'condaPackRun' not found in project ':transforms-python'.
```

如上所述，将代码仓库升级至最新模板版本即可解决此错误。
:::

## Visual Studio Code

* 确保已安装 [Visual Studio Code ↗](https://code.visualstudio.com/)。
* 从 Visual Studio Code 网站或应用程序中的 **扩展** 选项卡安装 [Python 扩展 ↗](https://marketplace.visualstudio.com/items?itemName=ms-python.python)。
* 若要自动生成用于配置 Visual Studio Code 中 Python 解释器的设置文件，请运行命令 `./gradlew vsCode`。

## PyCharm

* 若要设置 Python 开发环境，请运行命令 `./gradlew condaDevelop`。

* 确保本地已安装 [JetBrains PyCharm ↗](https://www.jetbrains.com/pycharm/)。

* 按照 [此处 ↗](https://www.jetbrains.com/help/pycharm/open-projects.html) 所述步骤导入项目。

* 从状态栏上的 [Python 解释器选择器 ↗](https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html#widget) 中选择 **添加新解释器**。 <br><br>
   <br><br>

* 在 **添加 Python 解释器** 对话框的左侧窗格中，选择 **Virtualenv 环境**。 <br><br>
   <br><br>

* 选择 **现有环境**，并将 **解释器** 字段设置为您的 Conda 环境中的 Python 解释器。
  * 对于 Unix，Python 解释器路径为 <code>\<your-conda-environment-dir>/bin/python</code>。<br/>
  * 对于 Windows，Python 解释器路径为 <code>\<your-conda-environment-dir>\python.exe</code>。

:::callout{theme="success"}
根据测试插件是否启用，已安装的环境中将包含 `./python-functions/build/conda/run-env`、`./python-functions/build/conda/test-env` 或两者。如果您打算运行测试，应选择测试环境。
:::

* 选择 **确定**。
