function problema_de_practica_12_7()
  % Problema de práctica 12.7 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 523): la corriente de línea de un motor.
  % IL = P/(sqrt(3) VL fp).
  % Respuesta del libro: 46.31 A.
  p = 30e3; fp = 0.85; vl = 440;
  printf('IL = %.6g A\n', p / (sqrt(3) * vl * fp));
  printf('S = %.6g kVA\n', p / fp / 1e3);
  printf('Q = %.6g kvar\n', p / fp * sin(acos(fp)) / 1e3);
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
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
