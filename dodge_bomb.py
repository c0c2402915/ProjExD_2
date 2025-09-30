import os
import random
import sys
import pygame as pg


WIDTH, HEIGHT = 1100, 650
DELTA ={
    pg.K_UP:(0,-5),
    pg.K_DOWN:(0,+5),
    pg.K_LEFT:(-5,0),
    pg.K_RIGHT:(+5,0),
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    """
    引数:こうかとんRect or 爆弾Rect
    戻り値:判定効果タプル(横方向,縦方向)
    画面内:True/画面外:False
    """
    yoko =True
    tate =True
    if rct.left < 0 or WIDTH < rct.right: #横方向にはみだしていたら
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom: #縦方向にはみだしていたら
        tate = False
    return yoko,tate    


def gameover(screen: pg.Surface) -> None:
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bk_img = pg.Surface(WIDTH,HEIGHT) #背景
    pg.draw.rect(bk_img,(0,0,0),(screen,WIDTH,HEIGHT)) #背景黒
    bk_img.set_alpha(200) #透明
    screen.blit(bk_img,[WIDTH,HEIGHT])
    fonto = pg.font.Font(None, 80)
    txt = fonto.render("GameOver",True,(255,255,255))
    screen.blit(txt,[400,300])
    kk2_img = pg.transform.rotozoom(pg.image.load("fig/8.png"), 0, 0.9)
    screen.blit(kk2_img,[500,400])
    
    pg.display.update()
    pg.time.sleep(5)
    return screen



def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_img =pg.Surface((20,20)) #空のSurface
    pg.draw.circle(bb_img,(255,0,0),(10,10),10) #赤い爆弾円
    bb_img.set_colorkey((0,0,0)) #四隅の黒い部分を透過
    bb_rct = bb_img.get_rect() #爆弾rect
    bb_rct.centerx = random.randint(0,WIDTH) #爆弾横座標
    bb_rct.centery = random.randint(0,HEIGHT) #爆弾縦座標
    vx, vy = +5, +5 #爆弾の移動量
    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        screen.blit(bg_img, [0, 0]) 
        if kk_rct.colliderect(bb_rct):
            return gameover(screen)

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        for key,mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0] #横方向の移動量を加算
                sum_mv[1] += mv[1] #縦方向の移動量を加算
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True, True):
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])
        bb_rct.move_ip(vx,vy) #爆弾移動
        yoko, tate = check_bound(bb_rct)
        if not yoko: #横方向にはみでていたら
            vx *= -1
        if not tate: #縦方向にはみでていたら
            vy *= -1    
        screen.blit(kk_img, kk_rct)
        screen.blit(bb_img, bb_rct)
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
