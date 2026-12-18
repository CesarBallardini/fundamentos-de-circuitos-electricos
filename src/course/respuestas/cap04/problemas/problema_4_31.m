function problema_4_31()
  % Problema 4.31 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de tensión controlada por vx.
  % Fuentes de tensión con su resistor -> fuentes de corriente; LCK en b con vb = 12 - vx.
  g = 1/3 + 1/8 + 1/6;
  vx = (12 * g - 4) / (g + 1/3);
  printf('vx = %.6g V\n', vx);
end
