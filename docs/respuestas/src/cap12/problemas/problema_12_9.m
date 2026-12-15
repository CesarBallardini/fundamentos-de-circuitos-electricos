function problema_12_9()
  % Problema 12.9 (Alexander y Sadiku, 3.ª ed., sección 12.3): estrella-estrella de cuatro hilos balanceada.
  % Ia = 120/(20 + j15); In = Ia + Ib + Ic = 0 (un residuo de redondeo se imprime 0).
  il = 120 / ((1 + 2j) + (19 + 13j)) * fasor(1, [0 -120 120]);
  i_n = sum(il);
  if abs(i_n) < 1e-9 * abs(il(1)), i_n = 0; end
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  printf('In = %.6g A\n', i_n);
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
