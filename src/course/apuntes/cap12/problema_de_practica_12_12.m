function problema_de_practica_12_12()
  % Problema de práctica 12.12 (Alexander y Sadiku, 3.ª ed., sección 12.9, p. 534): la corriente dentro de la fuente.
  % Ramas: IAB = Vab/ZAB, ...; líneas: IaA = IAB − ICA, ...; fuente con la misma impedancia interna en las tres:
  % Iab = (IbB − IaA)/3 e Ica = Iab + IaA.
  % Respuesta del libro: Ica = 24.68∠−90° A, IcC = 37.25∠83.8° A, IAB = 15.556∠−75° A.
  v = [fasor(220, -30), fasor(220, -150), fasor(220, 90)];   % Vab, Vbc, Vca
  ip = v ./ [10 + 10j, 10 - 10j, 10];                         % IAB, IBC, ICA
  il = ip - ip([3 1 2]);                                      % IaA, IbB, IcC
  iab = (il(2) - il(1)) / 3;
  imprimir_fasor('Ica', iab + il(1), 'A');
  imprimir_fasor('IcC', il(3), 'A');
  imprimir_fasor('IAB', ip(1), 'A');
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
