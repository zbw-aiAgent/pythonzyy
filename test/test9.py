import pygame
import random
import sys

# 初始化pygame
pygame.init()

# 游戏窗口设置
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("太空射击游戏")

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 120, 255)
YELLOW = (255, 255, 0)


# 玩家设置
class Player:
    def __init__(self):
        self.width = 50
        self.height = 30
        self.x = WIDTH // 2 - self.width // 2
        self.y = HEIGHT - self.height - 20
        self.speed = 8
        self.color = BLUE
        self.bullets = []
        self.cooldown = 0
        self.health = 100
        self.score = 0

    def draw(self):
        # 绘制飞船主体
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        # 绘制飞船头部
        pygame.draw.polygon(
            screen,
            self.color,
            [
                (self.x + self.width // 2, self.y - 15),
                (self.x + 10, self.y),
                (self.x + self.width - 10, self.y),
            ],
        )
        # 绘制飞船翼
        pygame.draw.rect(screen, YELLOW, (self.x - 5, self.y + 10, 5, 15))
        pygame.draw.rect(screen, YELLOW, (self.x + self.width, self.y + 10, 5, 15))

        # 绘制生命值条
        pygame.draw.rect(screen, RED, (self.x, self.y + self.height + 5, self.width, 5))
        pygame.draw.rect(
            screen,
            GREEN,
            (self.x, self.y + self.height + 5, self.width * (self.health / 100), 5),
        )

    def move(self, direction):
        if direction == "left" and self.x > 0:
            self.x -= self.speed
        if direction == "right" and self.x < WIDTH - self.width:
            self.x += self.speed

    def shoot(self):
        if self.cooldown == 0:
            self.bullets.append(Bullet(self.x + self.width // 2 - 2, self.y))
            self.cooldown = 15

    def update(self):
        if self.cooldown > 0:
            self.cooldown -= 1


# 子弹类
class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 4
        self.speed = 10
        self.color = GREEN

    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)

    def move(self):
        self.y -= self.speed

    def off_screen(self):
        return self.y < 0


# 敌人类
class Enemy:
    def __init__(self):
        self.width = 40
        self.height = 40
        self.x = random.randint(0, WIDTH - self.width)
        self.y = random.randint(-100, -40)
        self.speed = random.uniform(1.0, 3.0)
        self.color = RED
        self.health = 30

    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        # 绘制敌人细节
        pygame.draw.circle(
            screen, YELLOW, (self.x + self.width // 2, self.y + self.height // 2), 8
        )
        pygame.draw.rect(screen, BLACK, (self.x + 5, self.y + 5, 10, 5))
        pygame.draw.rect(screen, BLACK, (self.x + self.width - 15, self.y + 5, 10, 5))

    def move(self):
        self.y += self.speed

    def off_screen(self):
        return self.y > HEIGHT

    def collide(self, bullet):
        return (
            self.x < bullet.x < self.x + self.width
            and self.y < bullet.y < self.y + self.height
        )


# 爆炸效果类
class Explosion:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 5
        self.max_radius = 20
        self.growing = True

    def draw(self):
        pygame.draw.circle(screen, YELLOW, (self.x, self.y), self.radius)
        pygame.draw.circle(screen, RED, (self.x, self.y), self.radius - 5)

    def update(self):
        if self.growing:
            self.radius += 1
            if self.radius >= self.max_radius:
                self.growing = False
        else:
            self.radius -= 1
        return self.radius <= 0


# 游戏初始化
player = Player()
enemies = []
explosions = []
enemy_spawn_timer = 0
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# 游戏主循环
running = True
while running:
    # 处理事件
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.shoot()

    # 玩家移动
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.move("left")
    if keys[pygame.K_RIGHT]:
        player.move("right")
    if keys[pygame.K_SPACE] and player.cooldown == 0:
        player.shoot()

    # 更新玩家
    player.update()

    # 生成敌人
    enemy_spawn_timer += 1
    if enemy_spawn_timer >= 60:  # 每60帧生成一个敌人
        enemies.append(Enemy())
        enemy_spawn_timer = 0

    # 更新敌人
    for enemy in enemies[:]:
        enemy.move()
        if enemy.off_screen():
            enemies.remove(enemy)
            player.health -= 5
            if player.health <= 0:
                running = False

    # 更新子弹
    for bullet in player.bullets[:]:
        bullet.move()
        if bullet.off_screen():
            player.bullets.remove(bullet)
            continue

        # 检测子弹与敌人的碰撞
        for enemy in enemies[:]:
            if enemy.collide(bullet):
                enemy.health -= 10
                if enemy.health <= 0:
                    explosions.append(
                        Explosion(
                            enemy.x + enemy.width // 2, enemy.y + enemy.height // 2
                        )
                    )
                    enemies.remove(enemy)
                    player.score += 10
                if bullet in player.bullets:
                    player.bullets.remove(bullet)
                break

    # 更新爆炸效果
    for explosion in explosions[:]:
        if explosion.update():
            explosions.remove(explosion)

    # 绘制背景
    screen.fill(BLACK)

    # 绘制星星
    for _ in range(5):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        pygame.draw.circle(screen, WHITE, (x, y), 1)

    # 绘制游戏对象
    player.draw()
    for bullet in player.bullets:
        bullet.draw()
    for enemy in enemies:
        enemy.draw()
    for explosion in explosions:
        explosion.draw()

    # 绘制分数和生命值
    score_text = font.render(f"分数: {player.score}", True, WHITE)
    health_text = font.render(f"生命值: {player.health}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(health_text, (WIDTH - 150, 10))

    # 更新显示
    pygame.display.flip()

    # 控制帧率
    clock.tick(60)

# 游戏结束显示
screen.fill(BLACK)
game_over_text = font.render("游戏结束!", True, RED)
final_score_text = font.render(f"最终分数: {player.score}", True, WHITE)
restart_text = font.render("按R键重新开始，按Q键退出", True, GREEN)

screen.blit(
    game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 50)
)
screen.blit(
    final_score_text, (WIDTH // 2 - final_score_text.get_width() // 2, HEIGHT // 2)
)
screen.blit(
    restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 50)
)

pygame.display.flip()

# 等待玩家选择重新开始或退出
waiting = True
while waiting:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            waiting = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                # 重新开始游戏
                exec(open(__file__).read())
            if event.key == pygame.K_q:
                waiting = False

pygame.quit()
sys.exit()
