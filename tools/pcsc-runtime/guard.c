#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <sys/file.h>
#include <unistd.h>

/* 锁跟随启动器与其子进程，容器被强制结束后由内核释放，避免陈旧 PID 阻止恢复。 */
int main(int argc, char **argv)
{
    if (argc < 3) return 2;
    int fd = open(argv[1], O_CREAT | O_RDWR, 0600);
    if (fd < 0 || flock(fd, LOCK_EX | LOCK_NB) < 0) {
        fprintf(stderr, "nSIM PC/SC runtime is already running or cannot acquire lock\n");
        return 1;
    }
    /* 固定保留 FD 9，监控协程对应的 shell 子进程可明确关闭它，避免 sleep 延迟释放锁。 */
    if (fd != 9) {
        if (dup2(fd, 9) < 0) return 1;
        close(fd);
    }
    /* 不设置 CLOEXEC，直到启动器、主程序与驱动均退出才允许接管同一目录。 */
    execvp(argv[2], argv + 2);
    perror("exec PC/SC runtime");
    return 1;
}
