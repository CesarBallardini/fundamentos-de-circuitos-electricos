function problema_12_16()
  % Problema 12.16 (Alexander y Sadiku, 3.ª ed., sección 12.4): corrientes de línea de una delta con IAC dada.
  % ICA = -IAC; IAB = ICA a -120°; Ia = IAB - ICA...; Z = VAB/IAB.
  ica = -fasor(10, -30);
  ifase = ica * fasor(1, -120) * fasor(1, [0 -120 120]);   % IAB, IBC, ICA
  il = ifase - ifase([3 1 2]);
  imprimir_fasor('a) Ia', il(1), 'A');
  imprimir_fasor('a) Ib', il(2), 'A');
  imprimir_fasor('a) Ic', il(3), 'A');
  imprimir_fasor('b) Z', 110 / ifase(1), 'Ω');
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
