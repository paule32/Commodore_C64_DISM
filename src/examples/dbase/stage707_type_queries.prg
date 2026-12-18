// Stage 707: Typpruefung im Konstruktor und bei Objekten
CLASS TString OF TObject
    PUBLIC Text = ""
    PUBLIC Length = 0
    PROCEDURE __ini__(AString)
        super().__ini__()
        IF NOT ISSTRING(AString)
            THROW NEW Exception("String erwartet")
        ENDIF
        Text = AString
        Length = LEN(AString)
        RETURN
ENDCLASS

SET DEBUG ON
TRY
    oString = NEW TString("Eine Textzeile")
    ? VARTYPE(oString)
    ? ISINSTANCE(oString, "TObject")
    ? oString.Text
    ? oString.Length
    ? ISNULL(NULL)
    ? ISNULL(0)
    oInvalid = NEW TString(123)
CATCH (Exception e)
    ? e.Message
    ? ISINSTANCE(e, "Exception")
ENDTRY
