from django import forms


class EmailScanForm(forms.Form):
    email_text = forms.CharField(
        label="Email Content",
        widget=forms.Textarea(
            attrs={
                "rows": 12,
                "placeholder": "Paste full email content here...",
                "class": "input-area",
            }
        ),
    )
