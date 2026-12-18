function problema_12_42()
  % Problema 12.42 (Alexander y Sadiku, 3.ª ed., sección 12.7): estrella de 30 − j40 Ω que absorbe 7.2 kW.
  % P = 3 IL^2 R: IL = sqrt(7200/3/30); VL = sqrt(3) IL |Z|.
  il = sqrt(7200 / 3 / 30);
  printf('IL = %.6g A\n', il);
  printf('VL = %.6g V\n', sqrt(3) * il * abs(30 - 40j));
end
