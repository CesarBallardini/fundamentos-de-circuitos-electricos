function varargout = practica_3_11()
  % Problema de practica 3.11 (Alexander y Sadiku, 3.a ed., seccion 3.8): fuente de corriente controlada por
  % corriente (figura 3.36). Planteo MNA: incognitas [vL; vLx; vR; vs; i10; i1]; i1 pasa por Vsense (0 V).
  % Respuesta del libro: i1 = -0.4286 A, i2 = 2.286 A, i3 = 2 A.
  A = [ 1/2 + 1,  0,     0,          -1/2, 0,  1;    % nodo L (salen 2 A por la fuente)
        0,        1/4,  -1/4,         0,   0, -1;    % nodo Lx
        0,       -1/4,   1/4 + 1/2,   0,   0,  1;    % nodo R (F1 extrae i1, entran 2 A)
       -1/2,      0,     0,           1/2, 1,  0;    % nodo s
        0,        0,     0,           1,   0,  0;    % vs = 10
        1,       -1,     0,           0,   0,  0];   % Vsense: vL - vLx = 0
  b = [-2; 0; 2; 0; 10; 0];
  x = A \ b;
  vL = x(1); vLx = x(2); vR = x(3); vs = x(4); i10 = x(5); i1 = x(6);
  P = [(vL - vs)^2/2, vL^2, (vLx - vR)^2/4, vR^2/2, vs*i10, (vL - vR)*2, vR*i1];
  r = struct('A', A, 'b', b, 'i1', i1, 'i2', vL, 'i3', vR/2, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('i1 = %.4f A\ni2 = %.4f A\ni3 = %.4f A\n', r.i1, r.i2, r.i3);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = practica_3_11();
%! assert(r.i1, -3/7, 1e-12);
%! assert(r.i2, 16/7, 1e-12);
%! assert(r.i3, 2, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
