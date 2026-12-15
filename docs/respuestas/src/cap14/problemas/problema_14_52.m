function problema_14_52()
  % Problema 14.52 (Alexander y Sadiku, 3.ª ed., sección 14.7): resistencia de un pasaaltas RL de 100 kHz.
  % R = ωc·L con ωc = 2π·100 kHz y L = 40 mH.
  L = 40e-3;
  fc = 100e3;
  printf('R = %.6g Ω\n', 2 * pi * fc * L);
end
