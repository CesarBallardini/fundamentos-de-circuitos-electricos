function problema_12_59()
  % Problema 12.59 (Alexander y Sadiku, 3.ª ed., sección 12.9): estrella de 0.2 mF, 40 Ω y 10 mH a 60 Hz.
  % ZA = 1/(jω 0.2 mF), ZB = 40 Ω, ZC = jω 10 mH; Millman da VNn; VAN = Van - VNn.
  w = 2 * pi * 60;
  z = [1 / (1j * w * 0.2e-3), 40, 1j * w * 10e-3];
  v = fasor(100, [0 -120 120]);
  vc = v - millman(v, z);                     % VAN, VBN, VCN
  imprimir_fasor('VAN', vc(1), 'V');
  imprimir_fasor('VBN', vc(2), 'V');
  imprimir_fasor('VCN', vc(3), 'V');
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function vnn = millman(v, z)
  % Tensión VNn del neutro de una estrella sin neutro: sum(V./Z)/sum(1./Z), con V las fuentes respecto de n.
  vnn = sum(v ./ z) / sum(1 ./ z);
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
