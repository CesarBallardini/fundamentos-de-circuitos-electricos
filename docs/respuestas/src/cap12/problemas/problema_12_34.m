function problema_12_34()
  % Problema 12.34 (Alexander y Sadiku, 3.ª ed., sección 12.7): corriente y potencia de una estrella de 10 − j16 Ω.
  % IL = Vp/|Z|; S = 3 Vp^2/conj(Z).
  vp = 220 / sqrt(3);
  z = 10 - 16j;
  printf('IL = %.6g A\n', vp / abs(z));
  imprimir_fasor('S', 3 * vp^2 / conj(z), 'VA');
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo el módulo y el ángulo; una parte menor que 1e-9 del módulo es 0.
  x = [real(z), imag(z)];
  x(abs(x) <= 1e-9 * abs(z)) = 0;
  u = '';
  if ~isempty(unidad), u = [' ' unidad]; end
  ancho = sum(double(nombre) < 128 | double(nombre) >= 192);   % caracteres, no bytes (UTF-8)
  printf('%s = %.6g%+.6gj%s\n', nombre, x(1), x(2), u);
  printf('%s = %.6g%s ∠ %.6g°\n', blanks(ancho), abs(z), u, atan2(x(2), x(1)) * 180 / pi);
end
