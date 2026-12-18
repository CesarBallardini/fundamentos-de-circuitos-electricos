function problema_14_51()
  % Problema 14.51 (Alexander y Sadiku, 3.ª ed., sección 14.7): resistencia de un pasabajas RL de 5 kHz.
  % R = ωc·L con ωc = 2π·5 kHz y L = 40 mH.
  L = 40e-3;
  fc = 5e3;
  printf('R = %.6g Ω\n', 2 * pi * fc * L);
end
