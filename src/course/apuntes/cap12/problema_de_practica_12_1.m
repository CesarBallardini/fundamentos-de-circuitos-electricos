function problema_de_practica_12_1()
  % Problema de práctica 12.1 (Alexander y Sadiku, 3.ª ed., sección 12.2, p. 508): las otras dos tensiones de fase.
  % Secuencia abc: Van = Vbn∠120°, Vcn = Vbn∠−120°.
  % Respuesta del libro: Van = 110∠150° V, Vcn = 110∠−90° V.
  vbn = fasor(110, 30);
  imprimir_fasor('Van', vbn * fasor(1, 120), 'V');
  imprimir_fasor('Vcn', vbn * fasor(1, -120), 'V');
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
