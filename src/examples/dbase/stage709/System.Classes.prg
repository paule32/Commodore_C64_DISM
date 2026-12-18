// ---------------------------------------------------------------------------
// File: System.Classes.prg
// Author: (c) 2026 Jens Kallup - paule32
// All rights reserved.
// ---------------------------------------------------------------------------
#ifndef CLASSES_PRG
#define CLASSES_PRG

#include "RuntimeDB"
#include "System.Objects"
#include "String"

CLASS TPersistent OF TObject

    PROCEDURE __ini__(AOwner)
        super().__ini__(self)
    RETURN

    PROCEDURE __del__()
        super().__del__()
    RETURN

ENDCLASS

CLASS TComponent OF TPersistent

    PROCEDURE __ini__(AOwner)
        super().__ini__(self)
    RETURN

    PROCEDURE __del__()
        super().__del__()
    RETURN

ENDCLASS

#endif  // CLASSES_PRG
