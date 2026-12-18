function problema_12_33()
  % Problema 12.33 (Alexander y Sadiku, 3.ª ed., sección 12.7): corriente y tensión de línea de una estrella de 4800 VA.
  % IL = |S|/(3 Vp); VL = sqrt(3) Vp.
  printf('IL = %.6g A\n', 4800 / (3 * 208));
  printf('VL = %.6g V\n', sqrt(3) * 208);
end
