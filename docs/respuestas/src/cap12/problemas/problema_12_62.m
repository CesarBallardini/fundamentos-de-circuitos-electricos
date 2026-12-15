function problema_12_62()
  % Problema 12.62 (Alexander y Sadiku, 3.ª ed., sección 12.9): fuente en delta a 60 Hz y estrella de R, C y L.
  % Nodal con la estrella equivalente (1-3: a, b, c; 4-6: A, B, C; 7: N); Iab = (IbB - IaA)/3.
  w = 2 * pi * 60;
  vl = fasor(110, [0 -120 120]);
  estrella = (vl - vl([3 1 2])) / 3;          % Van, Vbn, Vcn equivalentes
  zl = 1 + 1j * w * 2e-3;
  zs = [1 4 zl; 2 5 zl; 3 6 zl; 4 7 16; 5 7 1 / (1j * w * 133e-6); 6 7 1j * w * 27e-3];
  [~, il] = mna(zs, [1 0 estrella(1); 2 0 estrella(2); 3 0 estrella(3)], 7);
  imprimir_fasor('Iab', (il(2) - il(1)) / 3, 'A');
  imprimir_fasor('IbB', il(2), 'A');
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function [v, i] = mna(zs, fuentes, n)
  % Análisis nodal modificado de una red de fasores. zs: filas [nodo nodo Z]; fuentes: filas [nodo+ nodo- V];
  % nodos 1..n, el 0 es la referencia. v: tensiones de nodo; i: corriente que cada fuente entrega por su borne +.
  m = size(fuentes, 1);
  A = zeros(n + m);
  b = zeros(n + m, 1);
  for k = 1:size(zs, 1)
    p = real(zs(k, 1)); q = real(zs(k, 2)); y = 1 / zs(k, 3);
    if p > 0, A(p, p) = A(p, p) + y; end
    if q > 0, A(q, q) = A(q, q) + y; end
    if p > 0 && q > 0, A(p, q) = A(p, q) - y; A(q, p) = A(q, p) - y; end
  end
  for k = 1:m
    p = real(fuentes(k, 1)); q = real(fuentes(k, 2));
    if p > 0, A(p, n + k) = 1; A(n + k, p) = 1; end
    if q > 0, A(q, n + k) = -1; A(n + k, q) = -1; end
    b(n + k) = fuentes(k, 3);
  end
  x = A \ b;
  v = x(1:n);
  i = -x(n + 1:end);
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
