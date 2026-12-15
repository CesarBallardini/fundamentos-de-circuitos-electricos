function problema_13_85()
  % Problema 13.85 (Alexander y Sadiku, 3.ª ed., sección 13.9): vueltas del secundario para acoplar un altavoz.
  % 8/n^2 = 7200; N2 = n N1.
  n = sqrt(8 / 7200);   % 8/n^2 = 7200
  printf('N2 = %.6g vueltas\n', 3000 * n);
end
