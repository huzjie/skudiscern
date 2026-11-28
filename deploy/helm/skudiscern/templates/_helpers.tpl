{{- define "skudiscern.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "skudiscern.fullname" -}}
{{- printf "%s-%s" .Release.Name (include "skudiscern.name" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}
