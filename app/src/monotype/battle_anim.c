#include "global.h"
#include "battle_anim.h"

// The hack's own battle animation tasks, called from data/battle_anim_scripts.s.

extern const struct SpriteTemplate gMoonSpriteTemplate;

// Takes the moon away. A moon sprite stays until its data[0] is set, and the base only sets it in
// AnimTask_MoonlightEndFade, which also paints the whole field one colour. Moonblast wants the moon gone without that.
void AnimTask_MonotypeEndMoon(u8 taskId)
{
    u32 i;

    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].template == &gMoonSpriteTemplate)
            gSprites[i].data[0] = 1;
    }
    DestroyAnimVisualTask(taskId);
}
