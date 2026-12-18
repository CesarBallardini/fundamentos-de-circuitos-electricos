function problema_17_9()
  % Problema 17.9 (Alexander y Sadiku, 3.ª ed., sección 17.2): coseno de pico 10 rectificado en media onda, T = 8 s.
  % Coseno rectificado en media onda: a1 = 5; an = 20 cos(n pi/2)/(pi (1 - n^2)) para n >= 2.
  T = 8;   % período [s]
  a0 = 10 / pi;   % valor medio (cd)
  an = @(n) (n == 1) * 5 + (n ~= 1) .* 20 .* cos(n * pi / 2) ./ (pi * (1 - n.^2 + (n == 1)));   % coeficientes de cos nω0t
  bn = @(n) 0 * n;   % coeficientes de sen nω0t
  printf('a0 = %s\n', texto(a0));
  printf('an = %s\n', '$a_1 = 5$; $a_n = \dfrac{20\cos(n\pi/2)}{\pi(1 - n^2)}$, $n \geq 2$');
  printf('bn = %s\n', texto(0));
  printf('a1…a4 = %s\n', texto(limpio(an(1:4))));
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
