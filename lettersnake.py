import curses, random, time

def game(scr):
    h, w = scr.getmaxyx()
    snake = [[h//2, w//2]]
    body = "ARI🐼LILY🐢"
    collected = ""
    food = [random.randint(0, h-1), random.randint(0, w-1)]
    dx, dy = 0, 0
    scr.nodelay(0)
    
    while True:
        scr.clear()
        next_char = body[len(collected) % len(body)] if len(collected) < len(body) * 3 else "•"
        scr.addstr(food[0], food[1], next_char)
        
        for i, seg in enumerate(snake):
            char = collected[i] if i < len(collected) else "o"
            scr.addstr(seg[0], seg[1], char)
        
        scr.refresh()
        
        key = scr.getch()
        if key == curses.KEY_UP: dx, dy = -1, 0
        elif key == curses.KEY_DOWN: dx, dy = 1, 0
        elif key == curses.KEY_LEFT: dx, dy = 0, -1
        elif key == curses.KEY_RIGHT: dx, dy = 0, 1
        elif key == ord('q'): break
        
        if dx == 0 and dy == 0: continue
        
        head = [(snake[0][0] + dx) % h, (snake[0][1] + dy) % w]
        if head in snake: break
        
        snake.insert(0, head)
        
        if head == food:
            collected += body[len(collected) % len(body)] if len(collected) < len(body) * 3 else "•"
            food = [random.randint(0, h-1), random.randint(0, w-1)]
        else:
            snake.pop()

curses.wrapper(game)