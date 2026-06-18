# 第3周 Linux命令练习清单

> 在终端里逐个完成下面这些命令，做完的在 `[ ]` 里打 `[x]`

## 文件操作

- [ ] `ls -la` — 列出当前目录所有文件（含隐藏）
- [ ] `pwd` — 显示当前路径
- [ ] `mkdir test_dir` — 创建目录
- [ ] `cd test_dir && touch hello.txt` — 进目录并创建空文件
- [ ] `echo "Hello Linux" > hello.txt` — 写入内容到文件
- [ ] `cat hello.txt` — 查看文件内容
- [ ] `cp hello.txt hello_copy.txt` — 复制文件
- [ ] `mv hello_copy.txt hello2.txt` — 重命名
- [ ] `rm hello2.txt && cd .. && rm -r test_dir` — 删除文件和目录
- [ ] `find . -name "*.py"` — 查找当前目录下所有py文件

## 文本与进程

- [ ] `grep "def" *.py` — 在当前目录所有py文件中搜索"def"
- [ ] `tail -n 5 student_system.py` — 查看文件最后5行
- [ ] `ps aux | head` — 查看系统进程（前10行）
- [ ] `chmod +x student_system.py` — 给文件加执行权限
- [ ] `df -h` — 查看磁盘空间

## 网络

- [ ] `curl http://httpbin.org/get` — 发一个GET请求看返回
- [ ] `ping -c 3 baidu.com` — ping百度3次（Windows用 ping -n 3）

## 如果你用WSL/Linux虚拟机完成

额外加分：
- [ ] `which python3` — 找到Python安装位置
- [ ] `export MY_VAR=hello && echo $MY_VAR` — 环境变量
- [ ] `alias ll="ls -la"` — 创建一个别名
