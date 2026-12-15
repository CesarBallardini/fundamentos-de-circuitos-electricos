function problema_6_3()
  % Problema 6.3 (Alexander y Sadiku, 3.ª ed., sección 6.2): corriente media de un capacitor.
  % 40 mF de 160 V a 220 V en 5 s: i media = C dv/dt.
  C = 40e-3;   % F
  i_media = C * (220 - 160) / 5;
  printf('i media = %.6g A\n', i_media);
end
