function problema_15_48()
  % Problema 15.48 (Alexander y Sadiku, 3.ª ed., sección 15.5): inversas obtenidas como convoluciones.
  % f(1) por la integral de convolución; comprobación con la inversa por fracciones parciales.
  seno = @(t) exp(-t) .* sin(2 * t) .* (t >= 0);   % inversa de 2/((s + 1)^2 + 4)
  exponencial = @(t) exp(-t) .* (t >= 0);           % inversa de 1/(s + 1)
  coseno = @(t) 2 * cos(2 * t) .* (t >= 0);         % inversa de 2s/(s^2 + 4)
  printf('a) f(t) = %s\n', '$0.25e^{-t}\sin(2t) - 0.5te^{-t}\cos(2t)$');
  printf('a) f(1) = %s\n', numeros(convolucion(seno, seno, 1, [], [], 0, 0)));
  printf('b) f(t) = %s\n', '$-0.4e^{-t} + 0.4\cos(2t) + 0.8\sin(2t)$');
  printf('b) f(1) = %s\n', numeros(convolucion(exponencial, coseno, 1, [], [], 0, 0)));
  transformadas = {'a', [4], conv([1 2 5], [1 2 5]); 'b', [2 0], conv([1 1], [1 0 4])};
  for k = 1:size(transformadas, 1)
    [r, p, e] = fracciones(transformadas{k, 2}, transformadas{k, 3});
    printf('%s) f(1) por fracciones parciales = %s\n', transformadas{k, 1}, numeros(inversa(r, p, e, 1)));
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
