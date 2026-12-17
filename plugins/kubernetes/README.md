# Kubernetes

English · [简体中文](README.zh-CN.md)

Apply, diff and delete Kubernetes manifests, list pods, follow logs, watch rollouts, forward ports
and switch contexts and namespaces with `kubectl`, and write manifests faster with snippets. This is
a tool plugin: it adds commands to the command palette and the file, tab and editor menus, and Diff
and Apply buttons on the plugin toolbar of YAML files. It has no key binding.

## Requirements

The plugin starts these programs:

| Program      | Platform        | Used for                |
| ------------ | --------------- | ----------------------- |
| `kubectl`    | all             | Every command           |
| `sh`         | macOS and Linux | Apply Current File and Delete Current File |
| `powershell` | Windows         | Apply Current File and Delete Current File |

`sh` and Windows PowerShell come with the system. Install kubectl:

- **macOS:** `brew install kubectl`.
- **Linux:** the package repository or binary described at kubernetes.io/docs/tasks/tools.
- **Windows:** `winget install Kubernetes.kubectl`.

kubectl needs a kubeconfig with a current context, usually `~/.kube/config`, as created by your
cluster provider or by local tools such as kind, minikube or Docker Desktop.

Diff Current File runs a `diff` program. macOS and Linux include one. On Windows, put a `diff.exe`
on `PATH`, for example the one in Git for Windows (`C:\Program Files\Git\usr\bin`), or set
`KUBECTL_EXTERNAL_DIFF`.

## Commands

| Command | What it does |
| ------- | ------------ |
| Kubernetes: Apply Current File | Asks for confirmation, then in the terminal shows the current context and default namespace, runs `kubectl apply --dry-run=server -f <file>`, and asks you to type `yes` before running `kubectl apply -f <file>`. |
| Kubernetes: Diff Current File | Saves the current file and runs `kubectl diff -f <file>` in the terminal, which shows how the cluster would change. Exit code 1 means there are differences. |
| Kubernetes: Delete Current File | Asks for confirmation, then in the terminal shows the current context and default namespace, runs `kubectl delete --dry-run=server -f <file>`, and asks you to type `yes` before running `kubectl delete -f <file>`. |
| Kubernetes: Get Pods | Runs `kubectl get pods` in the terminal. |
| Kubernetes: Logs | Asks for a pod and runs `kubectl logs -f <pod>` in the terminal. Press Ctrl+C to stop following. |
| Kubernetes: Rollout Status | Asks for a workload such as `deployment/my-app` and runs `kubectl rollout status <workload>`, which waits until the rollout finishes. |
| Kubernetes: Port Forward | Asks for a pod or resource and a port mapping such as `8080:80`, and runs `kubectl port-forward <pod> <ports>`. Press Ctrl+C to stop forwarding. |
| Kubernetes: Current Context | Runs `kubectl config current-context` in the terminal. |
| Kubernetes: List Contexts | Runs `kubectl config get-contexts`, which marks the current context with `*`. |
| Kubernetes: Switch Context | Asks for a context name and runs `kubectl config use-context <name>`. |
| Kubernetes: Set Namespace | Asks for a namespace and runs `kubectl config set-context --current --namespace=<namespace>`. |

**Where they appear.** Apply Current File, Diff Current File and Delete Current File are available
for `.yaml` and `.yml` files and are in the file, tab and editor menus. Every `.yaml` and `.yml`
file also shows two plugin toolbar buttons: Diff Against Cluster for Diff Current File and Apply to
Cluster for Apply Current File. Winc cannot tell a manifest from other YAML files, so the buttons
also appear in files such as CI workflows. Apply still asks for confirmation as described below.
The other commands are always in the command palette.

**Applying.** Applying changes a real cluster, so it is checked twice. Winc asks for confirmation
first. The terminal then shows which context and namespace are used and the result of a
server-side dry run, which changes nothing. Only typing `yes` applies the file. Anything else stops
with "Not applied.".

**Deleting.** Delete Current File is checked twice in the same way. The dry run lists the objects
that would be deleted. Only typing `yes` deletes them.

**Inputs.** The pod for Logs and Port Forward can be a pod name, or a resource such as
`deployment/my-app` or `svc/my-app`, for which kubectl picks one of its pods. The pod, workload and
ports are remembered for the project. Hold ⌥ (Alt on Windows and Linux) while choosing a command to
change them. Switch Context and Set Namespace ask for the name every time.

**Problems.** When a manifest is not valid YAML, kubectl reports the file and line, for example
`error parsing app.yaml: error converting YAML to JSON: yaml: line 5: ...`. In the terminal these
lines become links. Hold ⌘ (Ctrl on Windows and Linux) and click to open the file at that line.

## Snippets

Type a prefix and pick the snippet from the completion list, or use Insert Snippet in the command
palette. All prefixes start with `k8s-`: `k8s-deployment`, `k8s-service`, `k8s-ingress`,
`k8s-configmap`, `k8s-secret`, `k8s-namespace`, `k8s-job`, `k8s-cronjob`, `k8s-statefulset`, `k8s-pvc`,
`k8s-hpa`, `k8s-serviceaccount`, `k8s-role` (Role and RoleBinding), and for use inside a container
`k8s-probes`, `k8s-resources`, `k8s-env` and `k8s-securitycontext`.

## Known limits

- The commands use the current context and its namespace. Switch Context and Set Namespace change
  them for every program that uses the same kubeconfig, not only for Winc.
- Apply, Diff and Delete are offered for every YAML file, including files that are not Kubernetes
  manifests. kubectl rejects such files.
- In a file with several YAML documents, kubectl counts the line of a YAML error from the start of
  the document that contains it, so the link can point above the real line.
- The snippets appear in every YAML file, since snippets cannot be limited to Kubernetes manifests.
- Kustomize directories (`kubectl apply -k`) and Helm charts are not supported.
- For a pod with several containers, Logs shows kubectl's default container.
- In a remote project the commands run on the remote host, which needs kubectl and a kubeconfig.
