function problema_12_53()
  % Problema 12.53 (Alexander y Sadiku, 3.ª ed., sección 12.8): estrella sin neutro con j100, 60 y 80 Ω.
  % Millman: VNn = sum(V./Z)/sum(1./Z); I = (V - VNn)./Z; S = sum |I|^2 Z. También con 100 Ω en la fase a.
  v = fasor(240, [0 -120 120]);
  z = [100j, 60, 80];
  vnn = millman(v, z);
  il = (v - vnn) ./ z;
  s = sum(abs(il).^2 .* z);
  zr = [100, 60, 80];                         % la rama a como resistor de 100 Ω
  ir = (v - millman(v, zr)) ./ zr;
  imprimir_fasor('a) Ia', il(1), 'A');
  imprimir_fasor('a) Ib', il(2), 'A');
  imprimir_fasor('a) Ic', il(3), 'A');
  printf('b) P = %.6g W\n', real(s));
  imprimir_fasor('b) S', s, 'VA');
  imprimir_fasor('VNn', vnn, 'V');
  imprimir_fasor('con 100 Ω resistivo: a) Ia', ir(1), 'A');
  imprimir_fasor('con 100 Ω resistivo: a) Ib', ir(2), 'A');
  imprimir_fasor('con 100 Ω resistivo: a) Ic', ir(3), 'A');
  printf('con 100 Ω resistivo: b) P = %.6g W\n', sum(abs(ir).^2 .* zr));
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
