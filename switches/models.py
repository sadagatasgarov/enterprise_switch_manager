from django.db import models

class NetworkDevice(models.Model):
    DEVICE_TYPES = [
        ("cisco", "Cisco Switch"),
        ("huawei", "Huawei Switch"),
        ("juniper", "Juniper Switch"),
    ]
    name = models.CharField(max_length=200)
    ip_address = models.GenericIPAddressField()
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    device_type = models.CharField(max_length=50, choices=DEVICE_TYPES)

    def __str__(self):
        return f"{self.name} ({self.ip_address})"
    
    
class Interface(models.Model):
    device = models.ForeignKey(NetworkDevice, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=100, blank=True)
    vlan = models.IntegerField(null=True, blank=True)
    mac_security_limit = models.IntegerField(default=1)
    
    
class VLAN(models.Model):
    device = models.ForeignKey(NetworkDevice, on_delete=models.CASCADE)
    vlan_id = models.IntegerField()
    name = models.CharField(max_length=50)
    

class TaskLog(models.Model):
    device = models.ForeignKey(NetworkDevice, on_delete=models.CASCADE)
    interface = models.ForeignKey(Interface, null=True, blank=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    timestamp = models.DateTimeField(auto_now_add=True)
