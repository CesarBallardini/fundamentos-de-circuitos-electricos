function problema_15_47()
  % Problema 15.47 (Alexander y Sadiku, 3.ª ed., sección 15.5): respuesta al impulso y al escalón.
  % Inversas por fracciones parciales; comprobación de b) como h * u, la integral de h(t).
  % a) h(t): un término (numerador, denominador, retardo) por fila.
  f_a = {[1 0], conv([1 1], [1 2]), 0};
  % b) y(t): un término (numerador, denominador, retardo) por fila.
  f_b = {[1], conv([1 1], [1 2]), 0};
  printf('a) h(t) = %s\n', '$-e^{-t} + 2e^{-2t}$');
  printf('a) h(1) = %s\n', numeros(valor(f_a, 1.0)));
  printf('b) y(t) = %s\n', '$e^{-t} - e^{-2t}$');
  printf('b) y(1) = %s\n', numeros(valor(f_b, 1.0)));
  incisos = {'a', f_a; 'b', f_b};
  for i = 1:size(incisos, 1)
    [inciso, terminos] = incisos{i, :};
    for j = 1:size(terminos, 1)
      cual = '';
      if ~isempty(inciso), cual = [inciso ') ']; end
      if size(terminos, 1) > 1, cual = sprintf('%stérmino %d: ', cual, j); end
      [r, p, e, k] = fracciones(terminos{j, 1}, terminos{j, 2});
      printf('%spolos = %s\n', cual, numeros(p));
      printf('%sresiduos = %s\n', cual, numeros(r));
      if max(e) > 1, printf('%spotencias de los términos r/(s − p)^k = %s\n', cual, numeros(e)); end
      if ~isempty(k), printf('%sparte entera = %s\n', cual, numeros(k)); end
    end
  end
  h = @(t) -exp(-t) + 2 * exp(-2 * t);   % la h(t) de a), sin escalón: la integral va de 0 a t
  printf('b) y(1) por h ∗ u = %s\n', numeros(convolucion(h, @(t) ones(size(t)), 1, [], [], 0, 0)));
end

function [r, p, e, k] = fracciones(num, den)
  % Residuos r, polos p, potencia e de cada término r/(s - p)^e y parte entera k de num/den (residue),
  % ordenados por polo (parte real y después imaginaria, de menor a mayor) y potencia, como en Python.
  [r, p, k, e] = residue(num, den);
  [~, orden] = sortrows([round(real(p) * 1e9), round(imag(p) * 1e9), e]);
  r = r(orden);
  p = p(orden);
  e = e(orden);
end

function f = inversa(r, p, e, t)
  % Parte regular de la inversa en t >= 0: suma de r t^(e-1)/(e-1)! e^(pt), las fracciones término a término.
  terminos = r .* t .^ (e - 1) ./ factorial(e - 1) .* exp(p * t);
  f = real(sum(terminos));
  if abs(f) < 1e-9 * sum(abs(terminos))   % residuo de redondeo de una suma que se anula: va a cero
    f = 0;
  end
end

function y = convolucion(x, h, t, cortes_x, cortes_h, inicio_x, inicio_h)
  % (x * h)(t) = integral de x(l) h(t - l) dl, con l desde el comienzo de x hasta t menos el comienzo de h,
  % por tramos entre los saltos de x (cortes_x) y los de h(t - l) (t menos cada uno de cortes_h).
  a = inicio_x;
  b = t - inicio_h;
  y = 0;
  if b <= a, return; end
  c = [cortes_x, t - cortes_h];
  puntos = unique([a, c(c > a & c < b), b]);
  for k = 1:numel(puntos) - 1
    y = y + integral(@(l) x(l) .* h(t - l), puntos(k), puntos(k + 1), 'AbsTol', 1e-12, 'RelTol', 1e-10);
  end
end

function f = valor(terminos, t)
  % f(t): cada término racional, invertido por fracciones parciales, retardado y multiplicado por u(t - T).
  f = 0;
  for j = 1:size(terminos, 1)
    retardo = terminos{j, 3};
    if t >= retardo
      [r, p, e] = fracciones(terminos{j, 1}, terminos{j, 2});
      f = f + inversa(r, p, e, t - retardo);
    end
  end
end

function texto = numeros(valores)
  % Texto de uno o varios números: 6 cifras, complejos como a+bj y las partes de redondeo en cero.
  cero = 1e-9 * max(abs(valores(:)));   % menor que esto, relativo al mayor, es redondeo
  partes = cell(1, numel(valores));
  for k = 1:numel(valores)
    re = real(valores(k));
    im = imag(valores(k));
    if abs(re) <= cero, re = 0; end
    if abs(im) <= cero, im = 0; end
    partes{k} = sprintf('%.6g', re + 0);
    if im ~= 0, partes{k} = [partes{k} sprintf('%+.6gj', im)]; end
  end
  texto = strjoin(partes, ', ');
end
