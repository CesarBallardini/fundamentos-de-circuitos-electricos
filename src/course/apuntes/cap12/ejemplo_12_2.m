function ejemplo_12_2()
  % Ejemplo 12.2 (Alexander y Sadiku, 3.ª ed., sección 12.3, pp. 511–512): corrientes de un Y-Y de tres conductores.
  % Equivalente por fase: ZY = línea + carga; Ia = Van/ZY y las otras giradas.
  % Respuesta del libro: ZY = 16.155∠21.8° Ω; Ia = 6.81∠−21.8° A, Ib = 6.81∠−141.8° A, Ic = 6.81∠98.2° A.
  z_y = (5 - 2j) + (10 + 8j);                 % línea más carga, por fase
  il = fasor(110, [0 -120 120]) / z_y;        % Ia, Ib, Ic
  imprimir_fasor('ZY', z_y, 'Ω');
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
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
