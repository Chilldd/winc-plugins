# Kubernetes

[English](README.md) · 简体中文

使用 `kubectl` 应用、比较与删除 Kubernetes 清单，列出 Pod，持续查看日志，跟踪发布进度，转发端口，以及切换上下文与
命名空间，并通过代码片段更快地编写清单。本插件为工具插件，在命令面板以及文件、标签与编辑区的右键菜单中提供命令，
并在 YAML 文件的插件栏上提供比较与应用按钮。本插件不提供快捷键。

## 所需程序

本插件启动以下程序：

| 程序         | 平台            | 用途                |
| ------------ | --------------- | ------------------- |
| `kubectl`    | 全部            | 所有命令            |
| `sh`         | macOS 与 Linux  | 应用当前文件与删除当前文件中的对象 |
| `powershell` | Windows         | 应用当前文件与删除当前文件中的对象 |

`sh` 与 Windows PowerShell 为系统自带。kubectl 的安装方式如下：

- **macOS：** 执行 `brew install kubectl`。
- **Linux：** 按 kubernetes.io/docs/tasks/tools 的说明，使用软件包仓库或二进制文件安装。
- **Windows：** 执行 `winget install Kubernetes.kubectl`。

kubectl 需要一个设有当前上下文的 kubeconfig，通常为 `~/.kube/config`，由集群提供方或 kind、minikube、
Docker Desktop 等本机工具创建。

「比较当前文件」会运行 `diff` 程序。macOS 与 Linux 已自带该程序。在 Windows 上，请将 `diff.exe` 加入
`PATH`，例如 Git for Windows 中的 `C:\Program Files\Git\usr\bin`，或者设置 `KUBECTL_EXTERNAL_DIFF`。

## 命令

| 命令 | 作用 |
| ---- | ---- |
| Kubernetes：应用当前文件 | 先请求确认，然后在终端中显示当前上下文与默认命名空间，执行 `kubectl apply --dry-run=server -f <文件>`，并请您输入 `yes`，确认后执行 `kubectl apply -f <文件>`。 |
| Kubernetes：比较当前文件 | 保存当前文件，在终端中执行 `kubectl diff -f <文件>`，显示集群将发生的变化。退出码为 1 表示存在差异。 |
| Kubernetes：删除当前文件中的对象 | 先请求确认，然后在终端中显示当前上下文与默认命名空间，执行 `kubectl delete --dry-run=server -f <文件>`，并请您输入 `yes`，确认后执行 `kubectl delete -f <文件>`。 |
| Kubernetes：列出 Pod | 在终端中执行 `kubectl get pods`。 |
| Kubernetes：查看日志 | 询问 Pod，然后在终端中执行 `kubectl logs -f <Pod>`。按 Ctrl+C 停止跟踪。 |
| Kubernetes：查看发布状态 | 询问 `deployment/my-app` 这样的工作负载，然后执行 `kubectl rollout status <工作负载>`，等待发布完成。 |
| Kubernetes：端口转发 | 询问 Pod 或资源以及 `8080:80` 这样的端口映射，然后执行 `kubectl port-forward <Pod> <端口>`。按 Ctrl+C 停止转发。 |
| Kubernetes：当前上下文 | 在终端中执行 `kubectl config current-context`。 |
| Kubernetes：列出上下文 | 执行 `kubectl config get-contexts`，当前上下文以 `*` 标出。 |
| Kubernetes：切换上下文 | 询问上下文名称，然后执行 `kubectl config use-context <名称>`。 |
| Kubernetes：设置命名空间 | 询问命名空间，然后执行 `kubectl config set-context --current --namespace=<命名空间>`。 |

**可用范围。** 「应用当前文件」「比较当前文件」与「删除当前文件中的对象」适用于 `.yaml` 与 `.yml` 文件，并位于
文件、标签与编辑区的右键菜单中。每个 `.yaml` 与 `.yml` 文件的插件栏上还显示两个按钮：「与集群比较」对应
「比较当前文件」，「应用到集群」对应「应用当前文件」。Winc 无法区分清单与其他 YAML 文件，因此 CI 工作流等文件中
也会显示这两个按钮。「应用」仍按下文所述请求确认。其他命令始终位于命令面板中。

**应用。** 应用会更改真实的集群，因此需要两次确认。Winc 先请求确认。随后终端显示所用的上下文与命名空间，以及
不做任何更改的服务器端试运行结果。只有输入 `yes` 才会应用该文件，输入其他内容时显示「Not applied.」并停止。

**删除。** 「删除当前文件中的对象」同样需要两次确认。试运行会列出将被删除的对象，只有输入 `yes` 才会删除。

**运行时输入。** 「查看日志」与「端口转发」中的 Pod 可以是 Pod 名称，也可以是 `deployment/my-app` 或 `svc/my-app`
这样的资源，此时由 kubectl 选择其中一个 Pod。Pod、工作负载与端口按项目记住。如需修改，请在选择命令时按住 ⌥
（Windows 与 Linux 上为 Alt）。「切换上下文」与「设置命名空间」每次都会询问名称。

**问题。** 清单不是有效的 YAML 时，kubectl 会报告文件与行号，例如
`error parsing app.yaml: error converting YAML to JSON: yaml: line 5: ...`。这类行在终端中会成为链接。按住 ⌘
（Windows 与 Linux 上为 Ctrl）点击即可打开该文件并跳转到该行。

## 代码片段

输入前缀后在补全列表中选择片段，或在命令面板中使用「插入代码片段」。所有前缀均以 `k8s-` 开头：`k8s-deployment`、
`k8s-service`、`k8s-ingress`、`k8s-configmap`、`k8s-secret`、`k8s-namespace`、`k8s-job`、`k8s-cronjob`、
`k8s-statefulset`、`k8s-pvc`、`k8s-hpa`、`k8s-serviceaccount`、`k8s-role`（Role 与 RoleBinding），以及用于容器内部的
`k8s-probes`、`k8s-resources`、`k8s-env` 与 `k8s-securitycontext`。

## 已知限制

- 这些命令使用当前上下文及其命名空间。「切换上下文」与「设置命名空间」的更改对使用同一 kubeconfig 的所有程序
  生效，而不只是 Winc。
- 「应用」「比较」与「删除」对所有 YAML 文件都可用，包括并非 Kubernetes 清单的文件。kubectl 会拒绝这类文件。
- 在含有多个 YAML 文档的文件中，kubectl 从出错文档的开头计算 YAML 错误的行号，因此链接可能指向实际行之上的位置。
- 代码片段无法限定于 Kubernetes 清单，因此会出现在所有 YAML 文件中。
- 不支持 Kustomize 目录（`kubectl apply -k`）与 Helm chart。
- 对于含有多个容器的 Pod，「查看日志」显示 kubectl 的默认容器。
- 在远程项目中，命令在远程主机上运行，远程主机须安装 kubectl 并配置 kubeconfig。
