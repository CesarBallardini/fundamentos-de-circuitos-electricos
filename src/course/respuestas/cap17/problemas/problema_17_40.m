function problema_17_40()
  % Problema 17.40 (Alexander y Sadiku, 3.ª ed., sección 17.4): rampa de 2 a 0 en un RC con una fuente controlada 2vx.
  % H(s) = 12/(s + 8); w0 = pi.
  T = 2;   % período [s]
  w0 = 2 * pi / T;   % frecuencia fundamental [rad/s]
  a0 = 0.5;   % valor medio (cd)
  an = @(n) 2 * (1 - (-1).^n) ./ (n * pi).^2;   % coeficientes de cos nω0t
  bn = @(n) 2 ./ (n * pi);   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  h = @(s) 12 ./ (s + 8);   % vo/vs: vx = vs·4/(s + 8) y vo = 3vx (la fuente dependiente suma 2vx a vx)
  salida = @(n) h(1j * n * w0) .* cn(n);   % coeficientes de la salida
  cd_salida = 0;
  if c0 ~= 0
    cd_salida = real(c0 * h(0));   % cd de la salida, H(0) c0
  end
  printf('vs(t) = %s V\n', '$\dfrac12 + \displaystyle\sum_{n=1}^{\infty}\left[\dfrac{2(1 - (-1)^n)}{n^2\pi^2}\cos n\pi t + \dfrac{2}{n\pi}\,\text{sen}\,n\pi t\right]$');
  printf('vo(t) = %s V\n', '$0.75 + \displaystyle\sum_{n=1}^{\infty}\dfrac{12}{\sqrt{64 + n^2\pi^2}}\left[a_n\cos(n\pi t - \theta_n) + b_n\,\text{sen}(n\pi t - \theta_n)\right]$, $\theta_n = \tan^{-1}\dfrac{n\pi}{8}$');
  printf('Vo1, Vo2, Vo3 = %s V\n', texto(limpio(2 * salida(1:3))));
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
