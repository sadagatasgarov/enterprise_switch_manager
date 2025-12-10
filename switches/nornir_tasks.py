from nornir import InitNornir
from nornir.core.inventory import Inventory, Hosts, Groups, Defaults, Host
from nornir_netmiko.tasks import netmiko_send_command, netmiko_send_config
from .models import Switch


def load_inventory_from_db():

    hosts = Hosts()
    groups = Groups()
    defaults = Defaults()

    switches = Switch.objects.all()

    for sw in switches:
        hosts[sw.name] = Host(
            name=sw.name,
            hostname=sw.ip,
            platform=sw.platform,
            username=sw.username,
            password=sw.password
        )

    inventory = Inventory(hosts=hosts, groups=groups, defaults=defaults)
    return inventory


def get_nornir():
    """
    Every time Nornir is used, it loads hosts fresh from DB.
    """
    nr = InitNornir(inventory=load_inventory_from_db())
    return nr


def get_interfaces(hostname):
    nr = get_nornir()
    result = nr.filter(name=hostname).run(
        task=netmiko_send_command,
        command_string="show ip interface brief"
    )
    return result[hostname].result


def configure_switch(hostname, commands):
    nr = get_nornir()
    result = nr.filter(name=hostname).run(
        task=netmiko_send_config,
        config_commands=commands
    )
    return result[hostname].result


def search_mac(hostname, mac):
    nr = get_nornir()
    cmd = f"show mac address-table address {mac}"
    result = nr.filter(name=hostname).run(
        task=netmiko_send_command,
        command_string=cmd
    )
    return result[hostname].result

