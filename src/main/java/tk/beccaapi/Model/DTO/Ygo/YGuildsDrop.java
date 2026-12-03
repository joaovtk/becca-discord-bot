package tk.beccaapi.Model.DTO.Ygo;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;

public record YGuildsDrop(
    @NotNull 
    @NotBlank 
    String guildId
) {}
