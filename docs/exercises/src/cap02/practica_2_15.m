function varargout = practica_2_15()
  % Problema de practica 2.15 (Alexander y Sadiku, 3.a ed., seccion 2.7): red puente (figura 2.54).
  % Planteo MNA: incognitas [va; vt; vc; vr; iV]; i = -iV, Rab = 100/i.
  % Respuesta del libro: Rab = 40 ohm, i = 2.5 A.
  A = [1/13,  -1/13,               0,                 0,                 1;    % nodo a
       -1/13,  1/13 + 1/24 + 1/10, -1/24,             -1/10,             0;    % nodo t
       0,     -1/24,               1/24 + 1/20 + 1/30, -1/20,             0;    % nodo c
       0,     -1/10,              -1/20,              1/10 + 1/20 + 1/50, 0;    % nodo r
       1,      0,                  0,                 0,                 0];   % va = 100
  b = [0; 0; 0; 0; 100];
  x = A \ b;
  va = x(1); vt = x(2); vc = x(3); vr = x(4); iV = x(5);
  i = -iV;
  P = [(va - vt)^2/13, (vt - vc)^2/24, (vt - vr)^2/10, (vc - vr)^2/20, vc^2/30, vr^2/50, va*iV];
  % Delta t-c-r -> estrella, y luego serie y paralelo.
  par = @(r1, r2) r1*r2/(r1 + r2);
  s = 24 + 10 + 20;
  Rab_dy = 13 + 24*10/s + par(24*20/s + 30, 10*20/s + 50);
  r = struct('A', A, 'b', b, 'i', i, 'Rab', 100/i, 'Rab_dy', Rab_dy, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('Rab = %.4f ohm (delta-estrella: %.4f ohm)\ni = %.4f A\n', r.Rab, Rab_dy, i);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = practica_2_15();
%! assert(r.Rab, 40, 1e-12);
%! assert(r.i, 2.5, 1e-12);
%! assert(r.Rab_dy, r.Rab, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
