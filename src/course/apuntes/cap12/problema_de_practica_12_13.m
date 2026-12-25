function problema_de_practica_12_13()
  % Problema de práctica 12.13 (Alexander y Sadiku, 3.ª ed., sección 12.10, p. 538): tres wattímetros en la delta.
  % Punto común en B: P1 = Re(Vab Ia*), P2 = 0, P3 = Re(Vcb Ic*); comprobación con las resistencias de la delta.
  % Respuesta del libro: a) 2722 W, 0 W, 6177 W; b) 8899 W.
  a = fasor(1, 120);
  v = fasor(200, 0) * [1, a^2, a];           % Vab, Vbc, Vca
  ip = v ./ [10 - 5j, 16, 8 + 6j];           % IAB, IBC, ICA
  il = ip - ip([3 1 2]);                     % Ia = IAB − ICA, Ib = IBC − IAB, Ic = ICA − IBC
  p = [real(v(1) * conj(il(1))), 0, real(-v(2) * conj(il(3)))];
  printf('P1 = %.6g W\n', p(1));
  printf('P2 = %.6g W\n', p(2));
  printf('P3 = %.6g W\n', p(3));
  printf('PT = %.6g W\n', sum(p));
  printf('PT por resistores = %.6g W\n', sum(abs(ip).^2 .* [10, 16, 8]));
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
