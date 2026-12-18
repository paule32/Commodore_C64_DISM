CLASS TString OF TObject
    PUBLIC Text = ""
    PUBLIC Counter = 0
    PROCEDURE __ini__(AString)
        LOCAL Zeichen
        Text = ""
        Counter = 0
        DO WHILE .T.
            Zeichen = $(AString, Counter + 1, 1)
            IF Zeichen == ""
                EXIT
            ENDIF
            Text = Text + Zeichen
            Counter = Counter + 1
        ENDDO
        RETURN
ENDCLASS

oString = new TString("Hallo Welt")
? oString.Text
? oString.Counter
oString.Free()
