/* Stage 715: implementation shared by the Qt5 DLL and native ABI tests.
 * Include after d64_stage715_runtime.h and the output API declarations. */
#ifndef D64_STAGE715_CONSOLE
# ifdef _WIN32
#  define D64_STAGE715_CONSOLE DBaseConsoleWrite
# else
#  define D64_STAGE715_CONSOLE DBaseQtAppendConsole
# endif
#endif
#ifdef __cplusplus
extern "C" {
#endif
D64QT5_API void D64_STAGE715_CALL DBaseQtWriteIndirect(
    const char *const *text, const int *length,
    const struct DBaseQtOutputBindings *state)
{
    const int over = *state->debugOverride;
    const int console = over == -1 ? *state->formatScreen == 0 : over == 0;
    if (console) {
        D64_STAGE715_CONSOLE(*text, *length);
        return;
    }
    if (!*state->debugVisible) {
        *state->debugVisible = 1;
        DBaseQtSetDebugVisible(1);
    }
    /* The visibility call can process events. Do not load either operand
     * until it has returned, and do not reevaluate the selected output path. */
    DBaseQtAppendDebug(*text, *length);
}

D64QT5_API void D64_STAGE715_CALL DBaseQtMakeException(
    const DBaseQtExceptionBindings *s)
{
    /* Keep the same state transitions and allocation-failure behavior as
     * the original generated helper. Re-read state after each callback. */
    *s->temporary = (char *)s->allocate((size_t)*s->length + 1);
    if (*s->temporary) {
        s->copy(*s->temporary, *s->message, *s->length);
        (*s->temporary)[*s->length] = 0;
    }
    *s->object = s->create0 ? s->create0() : s->createOwner(NULL);
    if (*s->object)
        s->setMessage(*s->object, *s->temporary);
    if (*s->object) {
        const char *message = s->getMessage(*s->object);
        if (message) {
            *s->message = message;
            *s->length = (uint32_t)s->lengthOf(message);
        }
    }
    if (*s->object) {
        void **node = (void **)s->allocate(2 * sizeof(void *));
        if (node) {
            node[0] = *s->object;
            node[1] = *s->head;
            *s->head = node;
        }
    }
    s->release(*s->temporary);
    *s->temporary = NULL;
}
#ifdef __cplusplus
}
#endif
