# see films/template/cues.py for how this file works
dl = w('dumilim'); tk = w('takbo!')
s(.6, 'g:bird-3', -16, cut=.9, fade=.3); s(dl, 'g:wind-1', -14, cut=2.4, fade=.6); s(tk - .10, 'm:002', -12, 'pk')
for i in range(8): s(tk + .15 + i * .15, f'g:footstep_grass_00{i % 5}', -12, cut=.25, fade=.08)
M = [(0, D, 'wagon-wheels.ogg', .15, -20.5, .03, .4)]
