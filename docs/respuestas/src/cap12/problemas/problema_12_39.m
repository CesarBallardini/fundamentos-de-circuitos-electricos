function problema_12_39()
  % Problema 12.39 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia de una delta desbalanceada con líneas de 5 Ω.
  % Nodal con la estrella equivalente de la fuente (1-3: a, b, c; 4-6: A, B, C); P = sum |Ifase|^2 R.
  vl = fasor(100, [0 -120 120]);              % Vab, Vbc, Vca
  estrella = (vl - vl([3 1 2])) / 3;          % Van, Vbn, Vcn equivalentes
  zd = [8 - 6j, 10, 4 + 3j];                  % AB, BC, CA
  zs = [1 4 5; 2 5 5; 3 6 5; 4 5 zd(1); 5 6 zd(2); 6 4 zd(3)];
  v = mna(zs, [1 0 estrella(1); 2 0 estrella(2); 3 0 estrella(3)], 6);
  ifase = [v(4) - v(5), v(5) - v(6), v(6) - v(4)] ./ zd;
  printf('P carga = %.6g W\n', sum(abs(ifase).^2 .* real(zd)));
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
