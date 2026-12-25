function propio_12_7()
  % Ejemplo propio 12.7: las componentes simétricas de la carga de cuatro hilos (datos supuestos).
  % Corrientes del ejemplo propio 12.6; [I0; I1; I2] = A⁻¹ [Ia; Ib; Ic] con a = 1∠120°.
  % Resultado de los apuntes: I0 = 5.971∠20.36°, I1 = 14.318∠−12.09°, I2 = 1.006∠66.46° A.
  a = fasor(1, 120);
  A = [1, 1, 1; 1, a^2, a; 1, a, a^2];
  v = fasor(220, [0, -120, 120]).';
  z = [220^2 / 4400; 220^2 / 2200; fasor(220^2 / 3300, acosd(0.8))];
  i = v ./ z;
  y = 1 ./ z;
  vc = v - sum(v .* y) / sum(y);
  c = A \ i;
  cc = A \ (vc .* y);
  cv = A \ vc;
  abc = A \ (10 * [1; a^2; a]);
  acb = A \ (10 * [1; a; a^2]);
  imprimir_fasor('I0', c(1), 'A');
  imprimir_fasor('I1', c(2), 'A');
  imprimir_fasor('I2', c(3), 'A');
  printf('desbalance |I2|/|I1| = %.6g\n', abs(c(3)) / abs(c(2)));
  imprimir_fasor('S por secuencia positiva', 3 * v(1) * conj(c(2)), 'VA');
  imprimir_fasor('I1 con el neutro cortado', cc(2), 'A');
  imprimir_fasor('I2 con el neutro cortado', cc(3), 'A');
  imprimir_fasor('V0 con el neutro cortado', cv(1), 'V');
  imprimir_fasor('V1 con el neutro cortado', cv(2), 'V');
  imprimir_fasor('I1 de un conjunto abc de 10 A', abc(2), 'A');
  imprimir_fasor('I2 de un conjunto acb de 10 A', acb(3), 'A');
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
