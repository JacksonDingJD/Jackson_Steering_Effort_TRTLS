from Force import Force
import numpy


class CarBody:

  def __init__(self, m, mi, pos, vel, acc, apos, avel, aacc):
    self.m = m
    self.mi = mi
    self.pos = numpy.array(pos)
    self.vel = numpy.array(vel)
    self.acc = numpy.array(acc)
    self.apos = numpy.array(apos)
    self.avel = numpy.array(avel)
    self.aaccel = numpy.array(aacc)
    #at each update call there will be new forces
  def update(self, forces, t):
    xaccel, yaccel, zaccel = 0,0,0
    axacc, ayacc, azacc = 0,0,0
    for f in forces:
      tvec = numpy.cross([f.ip[0]-self.pos[0],
                             f.ip[1]-self.pos[1],
                             f.ip[2]-self.pos[2]],
                            [f.f[0], f.f[1], f.f[2]])
      xaccel += f.f[0]/self.m
      yaccel += f.f[1]/self.m
      zaccel += f.f[2]/self.m
      axacc += tvec[0]/self.mi[0]
      ayacc += tvec[1]/self.mi[1]
      azacc += tvec[2]/self.mi[2]  
    
    self.acc = numpy.array([xaccel, yaccel, zaccel])
    self.pos = self.pos + self.vel*t + 0.5*self.acc*t*t
    self.vel = self.vel + self.acc*t
    
    self.aacc = numpy.array([axacc, ayacc, azacc])
    self.apos = self.apos + self.avel * t + 0.5 * self.aacc * t * t
    self.avel = self.avel + self.aacc * t
    
    
