extends SceneTree
# Local visual proof of the supplied runner and supplied FBX.
func _initialize():
    inspect.call_deferred()
func inspect():
    var requests=[["Pace","Pip-Motion","Pip|Crouch",.17,-.5],["Rook","Pip-Motion","Pip|Run",.04,1.0],["Pip","Pip-Motion","Pip|Jump",.47,1.0]]
    if OS.get_environment("WITH_SAMPLES")=="1":
        requests.append_array([["Pace","run","",.33,.5],["Rook","idle","",.7,-.55],["Pip","jump","",.43,.65]])
    var view=load("res://TakeCheck.tscn")
    var work=OS.get_environment("W")
    for request in requests:
        var scene=view.instantiate()
        scene.runner=load("res://"+request[0]+".glb")
        scene.motion=load("res://"+request[1]+".fbx")
        scene.first_take=request[2]
        root.add_child(scene)
        if scene.issue!="":printerr("Take error ",scene.issue);quit(1);return
        scene.paused=true
        scene.orbit=request[4]
        scene.sample(scene.collection.get_animation(scene.takes[scene.selected]).length*request[3])
        scene.update_view()
        for i in range(5):await process_frame
        RenderingServer.force_draw(false)
        var image=root.get_texture().get_image()
        var file="Take-"+request[0]+"-"+request[1]+".jpg"
        if image.save_jpg(work+"/proofs/"+file,.965)!=OK:quit(1);return
        print(file)
        scene.free()
    quit()
