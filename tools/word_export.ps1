# Opens a DOCX in Microsoft Word (hidden), updates the table of contents and all fields
# (page numbers, header title), saves it, and optionally exports a PDF with heading bookmarks.
# Called by tools/build_docs.py. Requires Microsoft Word on Windows.
param(
    [Parameter(Mandatory = $true)][string]$Docx,
    [string]$Pdf = ""
)
$ErrorActionPreference = 'Stop'
$word = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Open($Docx, $false, $false, $false)
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() | Out-Null }
    foreach ($story in $doc.StoryRanges) {
        $range = $story
        while ($null -ne $range) {
            $range.Fields.Update() | Out-Null
            $range = $range.NextStoryRange
        }
    }
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() | Out-Null }
    # Leave compatibility mode (pandoc writes an older format), so Word does not warn on save.
    if ($doc.CompatibilityMode -lt 15) { $doc.Convert() }
    $doc.Save()
    if ($Pdf -ne "") {
        # 17 = wdExportFormatPDF, 0 = optimise for print, 1 = create bookmarks from headings
        $doc.ExportAsFixedFormat($Pdf, 17, $false, 0, 0, 1, 1, 0, $true, $true, 1)
    }
    $doc.Close(0)
    Write-Output "word_export: updated fields$(if ($Pdf -ne '') { ' and exported PDF' })"
}
finally {
    if ($null -ne $word) {
        $word.Quit()
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
    }
}
