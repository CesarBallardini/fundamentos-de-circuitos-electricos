function problema_17_13()
  % Problema 17.13 (Alexander y Sadiku, 3.ª ed., sección 17.2): semiondas senoidales de 10 y 20 de pico, alternadas.
  % h = 15 |sen t| - 5 sen t: a0 = 30/pi, an = 60/(pi (1 - n^2)) para n par, b1 = -5.
  T = 2 * pi;   % período [s]
  a0 = 30 / pi;   % valor medio (cd)
  an = @(n) 60 ./ (pi * (1 - n.^2 + (n == 1))) .* (1 - mod(n, 2));   % coeficientes de cos nω0t
  bn = @(n) -5 * (n == 1);   % coeficientes de sen nω0t
  printf('h(t) = %s\n', '$\dfrac{30}{\pi} - 5\,\text{sen}\,t - \dfrac{60}{\pi}\displaystyle\sum_{n\ \text{par}}\dfrac{\cos nt}{n^2 - 1}$');
  printf('a0 = %s\n', texto(a0));
  printf('a1…a4 = %s\n', texto(limpio(an(1:4))));
  printf('b1…b4 = %s\n', texto(limpio(bn(1:4))));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
