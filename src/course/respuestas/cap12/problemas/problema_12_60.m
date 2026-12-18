function problema_12_60()
  % Problema 12.60 (Alexander y Sadiku, 3.ª ed., sección 12.9): sistema monofásico de tres hilos.
  % Nodal: 1, 2 = bornes de las fuentes; 3, 4, 5 = cargas arriba, al medio y abajo; Io = (V3 - V5)/Z3.
  z3 = 12 + 5j;
  zs = [1 3 4; 0 4 4; 2 5 4; 3 4 15 - 10j; 4 5 30 + 20j; 3 5 z3];
  v = mna(zs, [1 0 220; 0 2 220], 5);
  imprimir_fasor('Io', (v(3) - v(5)) / z3, 'A');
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
