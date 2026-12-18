function ejemplo_15_14()
  % Ejemplo 15.14 (Alexander y Sadiku, 3.ª ed., sección 15.5, pp. 703–705): un pulso en un circuito RL.
  % io = is * h con la integral numérica; comprobación con Io(s) = (1 - e^(-2s))/(s(s + 1)).
  % Respuesta del libro: io(t) = (1 − e^(−t))u(t) − (1 − e^(−(t−2)))u(t − 2) A, que para t > 2 es (e² − 1)e^(−t).
  fuente = @(t) 1 * (t >= 0 & t < 2);               % is(t)
  respuesta_impulso = @(t) exp(-t) .* (t >= 0);      % h(t), con R = 1 ohm y L = 1 H
  terminos = {[1], [1 1 0], 0; [-1], [1 1 0], 2};    % Io(s) = (1 - e^(-2s))/(s(s + 1))
  printf('io(t) = %s\n', '(1 − e^(−t))u(t) − (1 − e^(−(t−2)))u(t − 2)');
  for t = 1:3
    printf('io(%d) = %s A\n', t, numeros(convolucion(fuente, respuesta_impulso, t, 2, [], 0, 0)));
  end
  for t = 1:3
    io = 0;
    for j = 1:size(terminos, 1)
      if t >= terminos{j, 3}
        [r, p, e] = fracciones(terminos{j, 1}, terminos{j, 2});
        io = io + inversa(r, p, e, t - terminos{j, 3});
      end
    end
    printf('io(%d) por la transformada = %s A\n', t, numeros(io));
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
