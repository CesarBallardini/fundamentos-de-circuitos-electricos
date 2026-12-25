function problema_de_practica_12_9()
  % Problema de práctica 12.9 (Alexander y Sadiku, 3.ª ed., sección 12.8, p. 526): una delta desbalanceada.
  % IAB = Vab/ZAB, IBC = Vbc/ZBC, ICA = Vca/ZCA; Ia = IAB − ICA, Ib = IBC − IAB, Ic = ICA − IBC.
  % Respuesta del libro: 18.05∠−41.06°, 29.15∠−139.8°, 31.87∠74.27° A.
  a = fasor(1, 120);
  v = fasor(200, 0) * [1, a^2, a];           % Vab, Vbc, Vca
  ip = v ./ [10 - 5j, 16, 8 + 6j];           % IAB, IBC, ICA
  il = ip - ip([3 1 2]);                     % Ia = IAB − ICA, Ib = IBC − IAB, Ic = ICA − IBC
  imprimir_fasor('IAB', ip(1), 'A');
  imprimir_fasor('IBC', ip(2), 'A');
  imprimir_fasor('ICA', ip(3), 'A');
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  imprimir_fasor('S carga', sum(v .* conj(ip)), 'VA');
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
