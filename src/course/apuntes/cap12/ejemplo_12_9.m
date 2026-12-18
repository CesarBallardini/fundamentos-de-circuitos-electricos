function ejemplo_12_9()
  % Ejemplo 12.9 (Alexander y Sadiku, 3.ª ed., sección 12.8, p. 526): estrella desbalanceada con neutro.
  % Con neutro, Ia = VAN/ZA, etc. (secuencia acb); In = -(Ia + Ib + Ic).
  % Respuesta del libro: Ia = 6.67∠0°, Ib = 8.94∠93.44°, Ic = 10∠−66.87° A; In = 10.06∠178.4° A.
  v = fasor(100, [0 120 -120]);               % VAN, VBN, VCN (acb)
  il = v ./ [15, 10 + 5j, 6 - 8j];
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  imprimir_fasor('In', -sum(il), 'A');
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
