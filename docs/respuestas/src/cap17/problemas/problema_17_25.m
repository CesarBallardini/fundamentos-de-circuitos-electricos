function problema_17_25()
  % Problema 17.25 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampa, cero y rampa negada, T = 3 s.
  % cn = (1/3)(1 - e^(-j2 th)) [j e^(-j th)/th - (1 - e^(-j th))/th^2], th = 2 n pi/3.
  T = 3;   % período [s]
  th = @(n) 2 * n * pi / 3;
  c0 = 0;   % valor medio (cd)
  cn = @(n) (1 - exp(-2j * th(n))) .* (1j * exp(-1j * th(n)) ./ th(n) - (1 - exp(-1j * th(n))) ./ th(n).^2) / 3;   % coeficientes complejos (n >= 1)
  an = @(n) 2 * real(cn(n));
  bn = @(n) -2 * imag(cn(n));
  printf('cn = %s\n', '$\dfrac{1 - e^{-j4n\pi/3}}{3}\left[\dfrac{je^{-j\theta}}{\theta} - \dfrac{1 - e^{-j\theta}}{\theta^2}\right]$, $\theta = \dfrac{2n\pi}{3}$');
  printf('f(t) = %s\n', '$\displaystyle\sum_{n=1}^{\infty}\left(a_n\cos\dfrac{2n\pi t}{3} + b_n\,\text{sen}\dfrac{2n\pi t}{3}\right)$, $a_n = 2\,\text{Re}\,c_n$, $b_n = -2\,\text{Im}\,c_n$');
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
