function problema_12_57()
  % Problema 12.57 (Alexander y Sadiku, 3.ª ed., sección 12.8): estrella desbalanceada sin neutro a 110 V.
  % Millman: VNn = sum(V./Z)/sum(1./Z); I = (V - VNn)./Z.
  v = fasor(110, [0 -120 120]);
  z = [80 + 50j, 20 + 30j, 60 - 40j];
  vnn = millman(v, z);
  il = (v - vnn) ./ z;
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  imprimir_fasor('VNn', vnn, 'V');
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
