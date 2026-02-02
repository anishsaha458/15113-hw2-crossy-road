from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from panda3d.core import CardMaker, Vec3
import math

TILE = 2

class Player:
    def __init__(self, game):
        self.node = game.render.attachNewNode("player")
        self.node.setPos(0, 0, 0)

        body = game.loader.loadModel("models/box")
        body.reparentTo(self.node)
        body.setScale(0.5, 0.4, 0.3)
        body.setColor(1, 1, 0.3, 1)

        head = game.loader.loadModel("models/box")
        head.reparentTo(self.node)
        head.setScale(0.3)
        head.setPos(0, 0.4, 0.2)
        head.setColor(1, 1, 0.3, 1)

        self.hop = 0

    def move(self, dx, dy):
        self.node.setX(self.node.getX() + dx * TILE)
        self.node.setY(self.node.getY() + dy * TILE)
        self.hop = 0.25

    def update(self, dt):
        if self.hop > 0:
            self.hop -= dt
            self.node.setZ(abs(math.sin(self.hop * 25)) * 0.4)
        else:
            self.node.setZ(0)

class CrossyBase(ShowBase):
    def __init__(self):
        super().__init__()
        self.disableMouse()

        # Camera
        self.camera.setPos(0, -16, 10)
        self.camera.lookAt(0, 6, 0)

        # Ground lanes
        for i in range(20):
            cm = CardMaker("lane")
            cm.setFrame(-10, 10, -1, 1)
            lane = self.render.attachNewNode(cm.generate())
            lane.setPos(0, i * TILE, -0.01)
            lane.setColor(0.3, 0.8, 0.3, 1 if i % 2 == 0 else 0.25)

        # Player
        self.player = Player(self)

        # Controls
        self.accept("w", self.player.move, [0, 1])
        self.accept("s", self.player.move, [0, -1])
        self.accept("a", self.player.move, [-1, 0])
        self.accept("d", self.player.move, [1, 0])

        self.taskMgr.add(self.update, "update")

    def update(self, task):
        dt = globalClock.getDt()
        self.player.update(dt)

        # Camera follow
        p = self.player.node.getPos()
        self.camera.setY(p.y - 16)
        self.camera.lookAt(p.x, p.y + 4, 0)

        return Task.cont

app = CrossyBase()
app.run()
