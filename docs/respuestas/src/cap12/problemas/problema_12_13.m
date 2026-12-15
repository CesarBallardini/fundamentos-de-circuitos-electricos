function problema_12_13()
  % Problema 12.13 (Alexander y Sadiku, 3.ª ed., sección 12.4): corriente de línea y potencia de una delta de 9 − j6 Ω.
  % Por fase: Ia = 110/(2 + ZΔ/3); P = 3 |Ia|^2 Re(ZΔ/3).
  z_y = (9 - 6j) / 3;
  ia = 110 / (2 + z_y);
  printf('IL = %.6g A\n', abs(ia));
  imprimir_fasor('Ia', ia, 'A');
  printf('P = %.6g W\n', 3 * abs(ia)^2 * real(z_y));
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
