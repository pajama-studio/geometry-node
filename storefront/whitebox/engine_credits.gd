extends SceneTree
func _initialize():
    var report:String="First Play  /  Desktop preview\n\nGodot Engine "+Engine.get_version_info().string+"\n\n"+Engine.get_license_text()+"\n\n"
    for entry in Engine.get_copyright_info():
        report+=str(entry.name)+"\n"
        for p in entry.parts:
            for line in p.copyright:
                report+=str(line)+"\n"
            report+=p.license+"\n"
        report+="\n"
    var texts:=Engine.get_license_info()
    var labels:=texts.keys()
    labels.sort()
    for k in labels:report+="\n"+str(k)+"\n\n"+str(texts[k])+"\n"
    var file:=FileAccess.open("res://ENGINE-LICENCES.txt",FileAccess.WRITE)
    file.store_string(report)
    file.close()
    print("Preserved ",labels.size()," engine licence texts")
    quit(0)

