function problema_4_68()
  % Problema 4.68 (Alexander y Sadiku, 3.ª ed., sección 4.8): resistor variable del lado de la fuente.
  % i del 10 ohm en función de R: i = (80 - 8R)/(30R + 200); se busca el máximo de |i| de 0 a 1 kohm.
  r = linspace(0, 1000, 100001);            % R de 0 a 1 kohm, cada 10 mohm
  i = (80 - 8 * r) ./ (30 * r + 200);       % corriente del 10 ohm
  [~, k] = max(abs(i));
  printf('R = %.6g Ω\n', r(k));
  printf('p máx 10 Ω = %.6g W\n', 10 * i(k)^2);
end
