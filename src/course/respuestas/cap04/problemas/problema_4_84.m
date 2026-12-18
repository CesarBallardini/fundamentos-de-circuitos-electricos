function problema_4_84()
  % Problema 4.84 (Alexander y Sadiku, 3.ª ed., sección 4.10): batería que cae a 10.8 V con 4 Ω.
  % i = 10.8/4; la caída interna de 1.2 V es RTh i.
  i = 10.8 / 4;
  printf('VTh = %.6g V\n', 12);
  printf('RTh = %.6g Ω\n', (12 - 10.8) / i);
end
