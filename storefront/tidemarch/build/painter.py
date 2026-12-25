from pathlib import Path
p=Path('studio.py')
s=p.read_text().replace("alpha=.235 if key=='Clear' else (.326 if glass else 1.)","alpha=.163 if key=='Clear' else (.299 if glass else 1.)").replace("('Copper','Gold','Brass')","('Copper','Gold','Brass','LightBrass','Tarnish','Tin','Steel')").replace('metal=.49','metal=.446')
s=s.replace(" m.diffuse_color=(*base,alpha);m.metallic=metal;m.roughness=rough",''' if not glass and key not in ('Light','Lamp','Prism','Flame','Dusk','Paper','White'):
  # A subtle paint binder in the native edition. Use Object so patch size follows metres.
  tree=m.node_tree;create=tree.nodes.new;link=tree.links.new
  coords=create('ShaderNodeTexCoord');coords.location=(-1160,40)
  mapping=create('ShaderNodeVectorMath');mapping.operation='MULTIPLY';mapping.location=(-958,62)
  wood=key in ('Oak','Beam','Chestnut','Sanded','Sawn','Cedar','Teak','Brawn','Pinewood')
  mapping.inputs[1].default_value=(.85,6.,7.) if wood else (1.2,1.2,2.643)
  link(coords.outputs['Object'],mapping.inputs[0])
  noise=create('ShaderNodeTexNoise');noise.location=(-724,57)
  noise.inputs['Scale'].default_value=2.735 if not wood else 3.17
  noise.inputs['Detail'].default_value=3.5;noise.inputs['Roughness'].default_value=.635
  link(mapping.outputs[0],noise.inputs['Vector'])
  ramp=create('ShaderNodeValToRGB');ramp.location=(-475,60)
  ramp.label='Enamel • glint to shade'
  dark=.781 if metal else .855 if wood else .896
  for elt,k,fac in zip(ramp.color_ramp.elements,(.205,.789),((dark+.014,dark,dark-.026),(1.096,1.078,1.051))):
   elt.position=k;elt.color=(*[min(1.,max(.001,u*v)) for u,v in zip(base,fac)],1.)
  link(noise.outputs['Fac'],ramp.inputs[0]);link(ramp.outputs[0],bs.inputs['Base Color'])
  bump=create('ShaderNodeBump');bump.location=(-412,-247)
  bump.inputs['Distance'].default_value=.0045 if wood else .0035
  bump.inputs['Strength'].default_value=.226 if wood else .146
  link(noise.outputs[0],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
 m.diffuse_color=(*base,alpha);m.metallic=metal;m.roughness=rough''')
s=s.replace('(.694,.805,1,1)','(.726,.864,1,1)').replace('3.47,(1,.797,.572),.118','3.65,(1,.832,.655),.159')
p.write_text(s)
