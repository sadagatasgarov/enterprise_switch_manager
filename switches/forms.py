from django import forms

class ConfigForm(forms.Form):
    commands = forms.CharField(widget=forms.Textarea(attrs={"rows":10, "cols":50}))

class MACSearchForm(forms.Form):
    mac_address = forms.CharField(max_length=17)
