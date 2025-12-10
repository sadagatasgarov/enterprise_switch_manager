from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from netmiko import ConnectHandler
from .models import NetworkDevice
import json


def device_list(request):
    devices = NetworkDevice.objects.all()
    return render(request, "device_list.html", {"devices": devices})


def device_interfaces(request, device_id):
    device = get_object_or_404(NetworkDevice, id=device_id)

    ssh = ConnectHandler(
        device_type="cisco_ios",
        host=device.ip_address,
        username=device.username,
        password=device.password,
    )
    output = ssh.send_command("show ip interface brief")
    interfaces = []

    for line in output.splitlines()[1:]:
        parts = line.split()
        p_iterface_name = parts[0].replace("/", "_")
        if len(parts) >= 6:
            interfaces.append({
                "name": p_iterface_name,
                "ip": parts[1],
                "status": parts[4],
                "protocol": parts[5],
            })
            
    ssh.disconnect()
    return render(request, "interfaces.html", {"device": device, "interfaces": interfaces})



def configure_interface(request, device_id, interface_name):
    device = NetworkDevice.objects.get(id=device_id)

    if request.method == "POST":
        payload = json.loads(request.body) # burada json moduluna ehtiyac var

        ssh = ConnectHandler(
            device_type="cisco_ios",
            host=device.ip_address,
            username=device.username,
            password=device.password
        )
        
        p_interface_name = interface_name.replace("_", "/")

        commands = [f"interface {p_interface_name}"]

        if payload.get("description"):
            commands.append(f"description {payload['description']}")

        if payload.get("shutdown") == "yes":
            commands.append("shutdown")
        else:
            commands.append("no shutdown")

        if payload.get("vlan"):
            commands.append(f"switchport access vlan {payload['vlan']}")

        if payload.get("port_security") == "enable":
            commands.append("switchport port-security")
        else:
            commands.append("no switchport port-security")

        ssh.send_config_set(commands)
        ssh.save_config()
        ssh.disconnect()
        return JsonResponse({"status": "success", "commands_sent": commands})

    return JsonResponse({"error": "POST method required"}, status=400)

