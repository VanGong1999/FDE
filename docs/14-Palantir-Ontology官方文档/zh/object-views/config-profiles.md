<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/config-profiles/
  原文标题: Documentation | Legacy Object Views > Configure profiles
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 配置用户配置文件

**用户配置文件**可用于配置如何针对具有不同角色的用户呈现对象视图。您可以使用用户配置文件来控制对象视图[标签页](/docs/foundry/object-views/config-tabs/)对不同用户的可见性，使他们能够看到符合自身需求的视图。

### 配置用户配置文件

对象浏览器由名为 `Hubble` 的服务提供支持。要在对象视图中将某个组作为用户配置文件使用，请在平台设置的 [**Groups** 标签页](/docs/foundry/security/users-and-groups/) 中添加以下 Hubble 属性：

* `hubble:isProfile` : `true`
* `hubble:displayName` : `Set a name you want end user to see`
* \[可选] `hubble:isDiscoverable` : `true`
  * 将 `hubble:isDiscoverable` 属性设置为 `true`，将使该用户配置文件对非该组成员的用户可见。如果省略此属性，则只有该组中的用户才能访问分配给此特定用户配置文件的视图。


新创建的用户配置文件最长可能需要五分钟才能在对象视图编辑器中可用。

### 为对象视图分配用户配置文件

用户配置文件按标签页级别分配，也就是说，您可以为每个标签页分配特定的用户配置文件。要向某个标签页添加用户配置文件，请打开编辑器侧边栏，在 **Tab** 设置中点击某个标签页，选择 **Visibility**，然后点击 **Add a profile**。


### 以用户身份切换用户配置文件

将用户配置文件添加到对象视图后，您可以在不同用户配置文件之间切换。在对象视图页眉中选择用户配置文件类型，即可打开包含可用用户配置文件的下拉菜单。您也可以通过点击对象视图顶部的 **Viewing Object As:** 找到同一个下拉菜单。


### 以编辑者身份切换用户配置文件

编辑对象视图时，您也可以访问不同的用户配置文件。这样，您将能够查看每个用户配置文件可以看到哪些标签页。


### 为用户设置默认用户配置文件

要为某个用户或用户组设置默认用户配置文件，请将其添加为该用户配置文件所对应组的成员。仅当某个用户只属于一个用户配置文件时，此操作才会生效。

:::callout{theme="warning"}
您最多可以向每个对象视图添加十个用户配置文件。
:::
