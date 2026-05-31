{{- define "pqc-platform.name" -}}
pqc-platform
{{- end -}}

{{- define "pqc-platform.labels" -}}
app.kubernetes.io/name: {{ include "pqc-platform.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end -}}

